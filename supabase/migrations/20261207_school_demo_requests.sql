-- Demo för gymnasiet (demo-gymnasiet.html): skolor bokar en demo för sina lärare.
-- Sparas i samma tabell som lärarnas demoförfrågningar, med kind = 'skola'.

alter table public.demo_requests
  add column if not exists kind text not null default 'larare' check (kind in ('larare', 'skola')),
  add column if not exists city text check (city is null or length(city) <= 120),
  add column if not exists teacher_count text check (teacher_count is null or teacher_count in ('1–3', '4–10', 'Fler än 10')),
  add column if not exists format text check (format is null or format in ('Digitalt', 'På plats i Stockholm', 'Spelar ingen roll')),
  add column if not exists timing text check (timing is null or length(timing) <= 200);

create or replace function public.request_school_demo(
  p_name text, p_role text, p_school text, p_email text, p_teachers text, p_format text,
  p_city text default null, p_phone text default null, p_timing text default null, p_message text default null
) returns json language plpgsql security definer set search_path = public as $$
declare
  v_name text := nullif(trim(coalesce(p_name, '')), '');
  v_school text := nullif(trim(coalesce(p_school, '')), '');
  v_email text := lower(trim(coalesce(p_email, '')));
  v_phone text := nullif(regexp_replace(trim(coalesce(p_phone, '')), '\s+', ' ', 'g'), '');
  v_city text := nullif(trim(coalesce(p_city, '')), '');
  v_timing text := nullif(trim(coalesce(p_timing, '')), '');
  v_msg text := nullif(trim(coalesce(p_message, '')), '');
begin
  if v_name is null or length(v_name) < 2 or length(v_name) > 120 then
    raise exception 'Skriv ditt namn.' using errcode = 'P0001';
  end if;
  if p_role is null or p_role not in ('Rektor', 'Biträdande rektor', 'Studie- och yrkesvägledare', 'Ämnesansvarig', 'Lärare', 'Annat') then
    raise exception 'Välj din roll.' using errcode = 'P0001';
  end if;
  if v_school is null or length(v_school) < 2 or length(v_school) > 160 then
    raise exception 'Skriv vilken skola det gäller.' using errcode = 'P0001';
  end if;
  if length(v_email) > 254 or v_email !~ '^[^@\s]+@[^@\s]+\.[a-z]{2,}$' then
    raise exception 'Skriv en giltig e-postadress.' using errcode = 'P0001';
  end if;
  if v_phone is not null and (length(v_phone) > 40 or v_phone !~ '^\+?[0-9 ()-]{6,}$') then
    raise exception 'Telefonnumret ser inte rätt ut.' using errcode = 'P0001';
  end if;
  if p_teachers is null or p_teachers not in ('1–3', '4–10', 'Fler än 10') then
    raise exception 'Välj ungefär hur många lärare som vill vara med.' using errcode = 'P0001';
  end if;
  if p_format is null or p_format not in ('Digitalt', 'På plats i Stockholm', 'Spelar ingen roll') then
    raise exception 'Välj hur ni vill ha demon.' using errcode = 'P0001';
  end if;
  if length(coalesce(v_city, '')) > 120 or length(coalesce(v_timing, '')) > 200 or length(coalesce(v_msg, '')) > 2000 then
    raise exception 'Texten är för lång.' using errcode = 'P0001';
  end if;
  -- Samma spärrar som för lärarnas demoförfrågningar (de delar tabell)
  if (select count(*) from demo_requests where email = v_email and created_at > now() - interval '1 day') >= 3 then
    raise exception 'Vi har redan fått din förfrågan. Vi hör av oss så snart vi kan.' using errcode = 'P0001';
  end if;
  if (select count(*) from demo_requests where created_at > now() - interval '1 hour') >= 20 then
    raise exception 'Många förfrågningar just nu. Försök igen om en stund eller mejla hej@ungekonom.se.' using errcode = 'P0001';
  end if;
  insert into demo_requests (kind, name, role, school, city, email, phone, teacher_count, format, timing, message)
  values ('skola', v_name, p_role, v_school, v_city, v_email, v_phone, p_teachers, p_format, v_timing, v_msg);
  return json_build_object('ok', true);
end $$;
revoke all on function public.request_school_demo(text, text, text, text, text, text, text, text, text, text) from public;
grant execute on function public.request_school_demo(text, text, text, text, text, text, text, text, text, text) to anon, authenticated;
