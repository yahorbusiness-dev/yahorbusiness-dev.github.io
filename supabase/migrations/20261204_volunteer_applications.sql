-- Intresseanmälningar från engagera-dig.html (ersätter Google-formuläret).
-- Ingen kan läsa eller skriva tabellen direkt; formuläret går via
-- apply_volunteer() och admins läser via admin-funktionen.

create table if not exists public.volunteer_applications (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  areas text[] not null,
  experience text check (experience is null or length(experience) <= 2000),
  time_commitment text not null check (time_commitment in ('Några timmar i månaden', '1–3 timmar i veckan', '3–5 timmar i veckan', '5+ timmar i veckan')),
  events text not null check (events in ('Ja', 'Nej', 'Kanske')),
  message text check (message is null or length(message) <= 2000),
  name text not null check (length(name) between 2 and 120),
  age int not null check (age between 13 and 99),
  email text not null check (length(email) <= 254),
  status text not null default 'ny' check (status in ('ny', 'kontaktad', 'klar'))
);
alter table public.volunteer_applications enable row level security;
revoke all on public.volunteer_applications from anon, authenticated;
create index if not exists volunteer_applications_created_idx on public.volunteer_applications (created_at desc);

create or replace function public.apply_volunteer(
  p_areas text[], p_time text, p_events text, p_name text, p_age int, p_email text,
  p_experience text default null, p_message text default null
) returns json language plpgsql security definer set search_path = public as $$
declare
  allowed text[] := array['Ekonomi och finans', 'Kommunikation och sociala medier', 'Marknadsföring', 'Försäljning och partnerskap',
    'Event och projektledning', 'Webb och utveckling', 'UX/UI och design', 'Foto och video', 'Innehåll och utbildningsmaterial',
    'Research och analys', 'Entreprenörskap och affärsutveckling', 'Spelutveckling', 'Annat'];
  v_areas text[];
  v_name text := nullif(trim(coalesce(p_name, '')), '');
  v_email text := lower(trim(coalesce(p_email, '')));
  v_exp text := nullif(trim(coalesce(p_experience, '')), '');
  v_msg text := nullif(trim(coalesce(p_message, '')), '');
begin
  select array_agg(distinct a) into v_areas from unnest(coalesce(p_areas, '{}')) a where a = any(allowed);
  if v_areas is null or cardinality(v_areas) = 0 then
    raise exception 'Välj minst ett område du vill arbeta med.' using errcode = 'P0001';
  end if;
  if p_time is null or p_time not in ('Några timmar i månaden', '1–3 timmar i veckan', '3–5 timmar i veckan', '5+ timmar i veckan') then
    raise exception 'Välj hur mycket tid du vill lägga.' using errcode = 'P0001';
  end if;
  if p_events is null or p_events not in ('Ja', 'Nej', 'Kanske') then
    raise exception 'Svara på frågan om events.' using errcode = 'P0001';
  end if;
  if v_name is null or length(v_name) < 2 or length(v_name) > 120 then
    raise exception 'Skriv ditt namn.' using errcode = 'P0001';
  end if;
  if p_age is null or p_age < 13 or p_age > 99 then
    raise exception 'Du behöver vara minst 13 år för att anmäla dig.' using errcode = 'P0001';
  end if;
  if length(v_email) > 254 or v_email !~ '^[^@\s]+@[^@\s]+\.[a-z]{2,}$' then
    raise exception 'Skriv en giltig e-postadress.' using errcode = 'P0001';
  end if;
  if length(coalesce(v_exp, '')) > 2000 or length(coalesce(v_msg, '')) > 2000 then
    raise exception 'Texten är för lång.' using errcode = 'P0001';
  end if;
  if (select count(*) from volunteer_applications where email = v_email and created_at > now() - interval '1 day') >= 3 then
    raise exception 'Vi har redan fått din anmälan. Vi hör av oss så snart vi kan.' using errcode = 'P0001';
  end if;
  if (select count(*) from volunteer_applications where created_at > now() - interval '1 hour') >= 30 then
    raise exception 'Många anmälningar just nu. Försök igen om en stund eller mejla hej@ungekonom.se.' using errcode = 'P0001';
  end if;
  insert into volunteer_applications (areas, experience, time_commitment, events, message, name, age, email)
  values (v_areas, v_exp, p_time, p_events, v_msg, v_name, p_age, v_email);
  return json_build_object('ok', true);
end $$;
revoke all on function public.apply_volunteer(text[], text, text, text, int, text, text, text) from public;
grant execute on function public.apply_volunteer(text[], text, text, text, int, text, text, text) to anon, authenticated;

-- Anmälningar sparas i ett år (som integritetspolicyn säger), sedan tas de bort
create or replace function public.purge_old_volunteer_applications()
returns void language sql security definer set search_path = public as $$
  delete from volunteer_applications where created_at < now() - interval '12 months';
$$;
revoke all on function public.purge_old_volunteer_applications() from public, anon, authenticated;
select cron.unschedule('purge-volunteer-applications') where exists (select 1 from cron.job where jobname = 'purge-volunteer-applications');
select cron.schedule('purge-volunteer-applications', '52 3 * * *', 'select public.purge_old_volunteer_applications()');
