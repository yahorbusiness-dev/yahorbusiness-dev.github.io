# UngEkonom – notes for Claude

Static site on GitHub Pages (this repo, branch `main`) with a Supabase backend
(project `psvjlxqdqcuhmafqorlv`).

## Adminpanelen

The admin panel is **not** on the public site. It lives in `_admin/` (Jekyll
never publishes folders starting with `_`) and is only opened from a Claude
session. When the user asks to open the admin panel ("öppna adminpanelen"):

1. Start a local server for that folder (`_admin/stitch-assets` is a symlink to
   the shared assets):
   `python3 -m http.server 8787 --directory _admin` (run it in the background).
2. Report port 8787 as the preview port so the page opens in the Claude app.
3. The user logs in with their admin account on the panel's own login form.

**Temporarily** it is also published at `/admin.html` for testing (`_config.yml`
includes `_admin`; `admin.html` loads `_admin/admin.js`). To make it local-only
again, delete `admin.html` and the `include` in `_config.yml`.

Only accounts with `app_metadata.role = 'admin'` can use it, and the `admin`
Edge Function (`supabase/functions/admin/`) checks that on every request. Admins also
need two-factor authentication (TOTP): the panel enrols an authenticator app on first
sign-in and asks for a code after each password sign-in; the function refuses JWTs whose
`aal` claim isn't `aal2`. A lost phone is fixed in the Supabase dashboard (Authentication →
Users → remove the MFA factor). Deploy the site and the `admin` function together: the function's
aal2 check refuses an older panel that can't do MFA ("Tvåstegsverifiering krävs"), so if the GitHub
Pages deploy lags, the live panel is locked out until it lands.

Admin panel → Mejl (`initMail` in `_admin/admin.js`, three steps: audience → e-mail from `MAIL_LIBRARY` → recipients and send; the earlier one-page view is kept as `initMailV1`, "Gamla vyn", until the user says it can go): reminder e-mails for students and teachers who
signed in before but not in the last 7 days. Static so far: drafts (`MAIL_TEMPLATES`, placeholders
`{förnamn}`/`{klass}`) are edited, previewed per recipient and saved in the browser's localStorage; the
Skicka button is disabled until an e-mail service (Resend/Brevo, key stored only in Supabase) is wired
up. Students in school classes get them too (the user's choice), so when sending goes live: add
reminders to `integritetspolicy.html` and the PUB, add an opt-out, and send at most one per week.

Admin panel → Demoförfrågningar (`initDemoRequests`): requests from `demo.html` ("Begär demo" buttons everywhere point
there). The form calls RPC `request_demo(name, school, email, phone?, role?, message?)` (validation, max 3 per e-mail per
day, 20 per hour in total); table `demo_requests` has RLS and no grants, admins read/update/delete through the `admin`
function (`demo_requests`, `set_demo_status`, `delete_demo_request`). Daily pg_cron job `purge-demo-requests` deletes rows
older than 12 months (stated in `integritetspolicy.html#demo`). No e-mail is sent yet (no SMTP).

Admin panel → Intresseanmälningar (`initVolunteerApplications`): the form on `engagera-dig.html#anmalan` (replaced the Google
Form; `stitch-assets/landing/volunteer.js`) calls RPC `apply_volunteer(areas[], time, events, name, age, email, experience?, message?)`
(areas filtered against a fixed list, age 13–99, max 3 per e-mail per day, 30 per hour in total). Table `volunteer_applications` has RLS
and no grants; admins read/update/delete through the `admin` function (`volunteer_applications`, `set_volunteer_status`,
`delete_volunteer_application`, sharing the FORMS block with the demo actions). Daily pg_cron job `purge-volunteer-applications`
deletes rows older than 12 months (`integritetspolicy.html#engagera`).

## Roles

- Students log in on `auth.html`, teachers on `larare-konto.html`. Each page
  only lets in its own kind of account; admin accounts can't log in on either.
- Teacher access is `app_metadata.role = 'teacher'`, set only by an admin.
  A teacher sign-up just sets `user_metadata.requested_role = 'teacher'`.

## Skolor, klasser och lektionspaket

- Tables `schools`, `school_teachers` (admin links an approved teacher to a school),
  `classes` (teacher-owned, unique `join_code`), `class_members`, `lesson_packages`;
  `lessons.package_id` marks a package's student lessons (first package: id `test-lektion`,
  title "Kom igång med privatekonomi"). See `supabase/migrations/`.
- Teachers create classes via RPC `create_class(name, code?, max_students=30, logo)` (code empty =
  random `PREFIX-XXXXXX`; own codes 6–16 chars A–Z/0–9/-) and change them later with
  `update_class(...)` ("Inställningar" on the class). Students join via `join_class(code)`, which
  refuses when the class is full (`classes.max_students`) and after 10 wrong codes per hour
  (`class_join_attempts`); a wrong code returns `{error}` instead of raising so the attempt is kept.
  A student can be in one class only (unique index on `class_members.user_id`; joining another class
  is refused). Teachers remove a student with `remove_class_member(class_id, user_id)` (person icon in
  the students table); the student keeps their account and can then join another class.
  RLS lets a teacher read only their own students' profiles and progress.
- Class logos: five brand-style SVGs in `CLASS_LOGOS` (`stitch-assets/app.js`), keys
  tillvaxt/spara/mal/budget/laget (`classes.logo`, check constraint).
- Admin panel → Skolor: create schools, link teachers, see classes and students.
- Students join on `oversikt.html` ("Gå med i din klass") and then see the package's
  lessons there. Lessons with a `package_id` are left out of Kurser and open only to
  class members and teachers (`CLASS_PACKAGES` in `stitch-assets/app.js`). Lessons with
  an empty `quiz` are completed after the last step.
- `larare.html` (`initTeacherPage`) is the real teacher view: school, own classes
  (tabs + "Ny klass" via `create_class`), join code with copy button, students and
  their package progress. The old made-up demo (`renderTeacherDemo`) sits behind
  "Visa exempel". A teacher without a `school_teachers` row is told to wait for UngEkonom.
- The teacher file ("Ladda ner lektionen" on `larare.html`) comes from the Edge Function
  `teacher-file` (teachers only). It serves `lesson_packages.teacher_file` from the
  private Storage bucket `teacher-files` if uploaded, else a generated placeholder PDF.
  Admin panel → Lektionspaket uploads/replaces that PDF (`upload_teacher_file` in the `admin` function,
  stored as `<package id>.pdf`).
- The package (for gymnasiet, 16–19) is one 50-minute lesson the teacher holds (25 min presentation incl. an
  intro to UngEkonom, 15 min budget task, 10 min wrap-up where students join the class) plus three student quiz
  tracks `klass-vardagsekonomi`, `klass-lan`, `klass-fonder` (4 steps + 5 questions each, category `klasspaket`).
  They replaced the SOS Barnbyar lessons `barnbyar-1..5` (December 2026). Lesson content is generated by
  `_tools/klasspaket_lektioner.py` (→ `supabase/migrations/20261207_klasspaket_lektioner.sql`). A fourth track,
  Aktier, is only a locked card (`PACKAGE_LOCKED` in `stitch-assets/app.js`: "Kontakta din lärare för att låsa upp
  resten av plattformen"), with no lesson row. Teachers can read students' progress only for package lessons (RLS).
- The teacher file is one PDF (14-slide bildspel, lärarhandledning with timings and facit, elevblad), built from
  `_tools/lararmaterial/*.html` with `node _tools/lararmaterial/build.js` into
  `_lektionsmaterial/kom-igang-med-privatekonomi.pdf`; upload it in Admin panel → Lektionspaket.

## Säkerhet

- supabase-js is self-hosted and pinned: `stitch-assets/vendor/supabase-js-2.45.4/supabase.min.js`
  (no third-party CDN scripts on any page).
- three.js is self-hosted the same way (`stitch-assets/vendor/three-0.160.0/`, with the RoomEnvironment and
  RoundedBoxGeometry add-ons); only the landing page draft `utkast/startsida-v2.html` uses it, via an importmap and
  `utkast/laptop3d.js` (the 3D laptop that opens on scroll).
- Lessons are completed only via RPC `complete_lesson(lesson_id, answers[])`: it grades the quiz
  from the original option indexes, requires class membership for package lessons, a minimum
  time since `user_lesson_progress.started_at`, and awards XP/streak once. Clients may only
  write `in_progress` rows (column grants + RLS) and only `display_name`/`daily_goal_minutes` in
  `profiles`.
- Newsletter sign-ups go through RPC `newsletter_subscribe(email)` (format check, dedupe, global
  rate limit); direct inserts into `subscribers` are not allowed.

## Lösenord

"Glömt lösenord?" on both login pages (and "Skicka återställningslänk" in the
admin panel) e-mails a Supabase recovery link to `nytt-losenord.html`, which must
be listed under Auth > URL Configuration > Redirect URLs. `index.html` forwards
recovery links that land on the site root.

## Logotyp

The logo is the UE mark (two white/blue shapes, paths in `stitch-assets/logo-mark.svg`). Files in `stitch-assets/`:
`logo.svg` (blue mark + "UngEkonom" wordmark as paths, used in every header/footer), `logo-mark.svg` (mark only;
headers switch to it under 640 px via `<picture>`), `logo-white.svg` (all white, for dark/blue backgrounds) and
`app-icon.svg` (white mark on a blue rounded square, the favicon on every page). The old symbol (blue square with a
rising line) is gone; don't reintroduce it. The 3D laptop lid in `utkast/laptop3d.js` draws the same mark.

## Styles

`stitch-assets/tailwind.css` is a prebuilt Tailwind v3 file. After adding new
classes, rebuild it (content: `*.html`, `utkast/**/*.html`, `utkast/**/*.js`, `_admin/*`,
`stitch-assets/app.js`).

## Undersidor i startsidans design

All public pages before login (`var-vision`, `samarbete`, `fragor-och-svar`, `kontakt`, `for-elever`, `for-larare`,
`for-gymnasieskolor`, `engagera-dig`, `integritetspolicy`) use the landing design: the same header
and footer as `index.html` (copied verbatim, anchors pointed at `index.html#...`), `stitch-assets/landing/landing.css`
plus `pages.css` (page hero, timeline, steps, FAQ, contact card) and `pages.js` (Lenis, header, reveal, counters, CTA
canvas, smooth FAQ, copy e-mail). They don't load `landing.js`, which needs the start page's hero and demos. They are
generated from one script (header/footer copied from `index.html`), so when the start page's header or footer changes,
update all of them. The footer has columns Lektioner, Sociala medier (only LinkedIn), I skolan and Om oss; the Nyheter column
(Artiklar, Nyhetsbrev, Press), the "Nyhetsbrevet startar snart" box and Instagram/TikTok/YouTube were removed at the
user's request.

## Filer

`README.md` has a map of every page. Live pages stay in the repo root under their current
names (they are the site's URLs; Supabase redirect URLs and e-mails point at them). Old
prototypes live in `utkast/` (`plattform-v1/` = the pre-MVP platform, also in git tag
`plattform-v1`); don't link to them from live pages.

## Integritet (GDPR)

`integritetspolicy.html` is the privacy policy (linked from public footers, the sign-up pages and
Inställningar). Students and teachers delete their own account in Inställningar → "Radera konto": they type
their e-mail over a faint grey copy of it, then RPC `request_account_deletion(p_email)` adds a row to
`account_deletions` (delete_after = now + 30 days). They can undo with `cancel_account_deletion()` until then.
The daily pg_cron job `purge-account-deletions` runs `purge_due_account_deletions()`, which deletes due users
from `auth.users` (all user data cascades; admins are never deleted). A second daily job,
`purge-inactive-accounts` → `purge_inactive_accounts()`, deletes non-admin accounts not used for two years
(latest of sign-in, profile activity, session refresh and creation), as the policy promises. Keep the policy
in sync when adding new personal data, trackers or sub-processors.
