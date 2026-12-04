-- Demoförfrågningar från lärare (demo.html). Ingen kan läsa eller skriva tabellen
-- direkt; formuläret går via request_demo() och admins läser via admin-funktionen.

create table if not exists public.demo_requests (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  name text not null check (length(name) between 2 and 120),
  school text not null check (length(school) between 2 and 160),
  email text not null check (length(email) <= 254),
  phone text check (phone is null or length(phone) <= 40),
  role text check (role is null or length(role) <= 120),
  message text check (message is null or length(message) <= 2000),
  status text not null default 'ny' check (status in ('ny', 'kontaktad', 'klar'))
);
alter table public.demo_requests enable row level security;
revoke all on public.demo_requests from anon, authenticated;
create index if not exists demo_requests_created_idx on public.demo_requests (created_at desc);

create or replace function public.request_demo(
  p_name text, p_school text, p_email text, p_phone text default null, p_role text default null, p_message text default null
) returns json language plpgsql security definer set search_path = public as $$
declare
  v_name text := nullif(trim(coalesce(p_name, '')), '');
  v_school text := nullif(trim(coalesce(p_school, '')), '');
  v_email text := lower(trim(coalesce(p_email, '')));
  v_phone text := nullif(regexp_replace(trim(coalesce(p_phone, '')), '\s+', ' ', 'g'), '');
  v_role text := nullif(trim(coalesce(p_role, '')), '');
  v_msg text := nullif(trim(coalesce(p_message, '')), '');
begin
  if v_name is null or length(v_name) < 2 or length(v_name) > 120 then
    raise exception 'Skriv ditt namn.' using errcode = 'P0001';
  end if;
  if v_school is null or length(v_school) < 2 or length(v_school) > 160 then
    raise exception 'Skriv vilken skola du arbetar på.' using errcode = 'P0001';
  end if;
  if length(v_email) > 254 or v_email !~ '^[^@\s]+@[^@\s]+\.[a-z]{2,}$' then
    raise exception 'Skriv en giltig e-postadress.' using errcode = 'P0001';
  end if;
  if v_phone is not null and (length(v_phone) > 40 or v_phone !~ '^\+?[0-9 ()-]{6,}$') then
    raise exception 'Telefonnumret ser inte rätt ut.' using errcode = 'P0001';
  end if;
  if length(coalesce(v_role, '')) > 120 or length(coalesce(v_msg, '')) > 2000 then
    raise exception 'Texten är för lång.' using errcode = 'P0001';
  end if;
  -- Spärrar mot spam: samma adress högst 3 gånger per dygn, alla tillsammans högst 20 per timme
  if (select count(*) from demo_requests where email = v_email and created_at > now() - interval '1 day') >= 3 then
    raise exception 'Vi har redan fått din förfrågan. Vi hör av oss så snart vi kan.' using errcode = 'P0001';
  end if;
  if (select count(*) from demo_requests where created_at > now() - interval '1 hour') >= 20 then
    raise exception 'Många förfrågningar just nu. Försök igen om en stund eller mejla hej@ungekonom.se.' using errcode = 'P0001';
  end if;
  insert into demo_requests (name, school, email, phone, role, message)
  values (v_name, v_school, v_email, v_phone, v_role, v_msg);
  return json_build_object('ok', true);
end $$;
revoke all on function public.request_demo(text, text, text, text, text, text) from public;
grant execute on function public.request_demo(text, text, text, text, text, text) to anon, authenticated;

-- Förfrågningar sparas i ett år (som integritetspolicyn säger), sedan tas de bort
create or replace function public.purge_old_demo_requests()
returns void language sql security definer set search_path = public as $$
  delete from demo_requests where created_at < now() - interval '12 months';
$$;
revoke all on function public.purge_old_demo_requests() from public, anon, authenticated;
select cron.unschedule('purge-demo-requests') where exists (select 1 from cron.job where jobname = 'purge-demo-requests');
select cron.schedule('purge-demo-requests', '47 3 * * *', 'select public.purge_old_demo_requests()');
