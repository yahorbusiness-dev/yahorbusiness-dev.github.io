# UngEkonom

UngEkonom är en gratis plattform för privatekonomi för unga, helt utan reklam. Här finns
artiklar, kurser och korta lektioner med quiz om budget, sparande och ekonomi i vardagen,
plus lektionspaket som lärare kan använda med sina klasser i skolan.

Sajten ligger live på GitHub Pages: **https://yahorbusiness-dev.github.io/**

## Hur det är byggt

- **Statisk sajt** med vanliga HTML-filer i roten av repot, publicerad med GitHub Pages
  (Jekyll) från grenen `main`. Det finns inget byggsteg för sidorna.
- **Supabase** som backend: inloggning, databas (Postgres med RLS), Storage och två
  Edge Functions. Databasändringar ligger i `supabase/migrations/`, funktionerna i
  `supabase/functions/`.
- **Delade resurser** i `stitch-assets/`: logiken för elev- och lärarappen
  (`app.js`), en förbyggd Tailwind v3-fil (`tailwind.css`), typsnitt, bilder och
  en självhostad, versionslåst supabase-js (`vendor/supabase-js-2.45.4/`). Inga
  skript laddas från tredjeparts-CDN.
- `_config.yml` styr vad Jekyll publicerar. `supabase/`, `CLAUDE.md` och `README.md`
  hålls utanför den publika sajten.

## Sidstruktur

### Publika sidor

| Sida | Innehåll |
| --- | --- |
| `index.html` | Startsidan |
| `for-elever.html` | För elever |
| `for-larare.html` | För lärare |
| `for-gymnasieskolor.html` | För skolor |
| `var-vision.html` | Om oss |
| `engagera-dig.html` | Engagera dig |
| `samarbete.html` | Samarbete |
| `fragor-och-svar.html` | Frågor och svar |
| `kontakt.html` | Kontakt |
| `integritetspolicy.html` | Integritetspolicy (GDPR) |

### Inloggning

| Sida | Innehåll |
| --- | --- |
| `auth.html` | Inloggning och registrering för elever |
| `larare-konto.html` | Inloggning och registrering för lärare |
| `nytt-losenord.html` | Välj nytt lösenord via återställningslänken från "Glömt lösenord?" |

### Elevappen

| Sida | Innehåll |
| --- | --- |
| `oversikt.html` | Elevens översikt: XP, streak, "Gå med i din klass" och klassens lektionspaket |
| `kurser.html` | Kurser och lektioner |
| `lektion.html` | En lektion med steg och quiz |

### Lärarappen

| Sida | Innehåll |
| --- | --- |
| `larare.html` | Lärarvyn: skola, egna klasser, anslutningskod, elever och deras framsteg, nedladdning av lärarmaterial |
| `planering.html` | Planering av lektioner |

### Admin

Adminpanelen ligger i `_admin/` (`index.html` och `admin.js`). Mappar som börjar med `_`
publiceras normalt inte av Jekyll, så panelen är tänkt att bara köras lokalt.
**Tillfälligt** är den också publicerad på `/admin.html` för test, via `include` i
`_config.yml`. Ta bort `admin.html` och den raden för att göra den lokal igen.

I panelen skapar man skolor, kopplar lärare till skolor, ser klasser och elever och laddar
upp lärarfiler (PDF) till lektionspaket.

### Stitch-prototyper

`index-stitch-preview.html` och `stitch-preview-*.html` (artiklar, artikel, events, kurser,
lektion, min resa, profil, sök, verktyg, video) är designprototyper från Stitch. De flesta
använder det äldre skriptet `stitch-assets/app-plattform-v1.js` och är inte en del av den
riktiga appen. `landing-preview.html` är en förhandsvisning av en ny landningssida och
`index-legacy.html` är den gamla startsidan.

## Roller

Det finns tre roller. Rollen sitter i `app_metadata.role` på kontot i Supabase och kan bara
sättas av en admin.

- **Elev** loggar in på `auth.html`. En elev går med i en klass med lärarens kod på
  `oversikt.html` och ser då klassens lektionspaket. En elev kan bara vara med i en klass
  åt gången. Lektioner klarmarkeras på servern (RPC `complete_lesson`), som rättar quizet
  och delar ut XP och streak.
- **Lärare** loggar in på `larare-konto.html`. När man registrerar sig som lärare sparas
  bara en förfrågan (`user_metadata.requested_role = 'teacher'`). En admin godkänner
  kontot (`role = 'teacher'`) och kopplar läraren till en skola. Därefter kan läraren skapa
  klasser med en anslutningskod, följa sina elevers framsteg i lektionspaketen, ta bort
  elever ur klassen och ladda ner lärarmaterialet (Edge Function `teacher-file`).
- **Admin** (`role = 'admin'`) använder bara adminpanelen och kan inte logga in på elev-
  eller lärarsidorna. Admin kräver tvåstegsverifiering (TOTP), och Edge Function `admin`
  kontrollerar roll och `aal2` vid varje anrop.

Varje inloggningssida släpper bara in sin egen sorts konto. RLS i databasen gör att en lärare
bara kan läsa sina egna elevers profiler och framsteg.

## Köra lokalt

Sajten är statisk, så det räcker med en enkel webbserver från repots rot:

```sh
python3 -m http.server 8000
```

Öppna sedan http://localhost:8000/. Sidorna pratar direkt med det riktiga Supabase-projektet,
så inloggning och data fungerar som på den publika sajten.

Adminpanelen körs från sin egen mapp (`_admin/stitch-assets` är en symlänk till de delade
resurserna):

```sh
python3 -m http.server 8787 --directory _admin
```

Öppna http://localhost:8787/ och logga in med ett adminkonto.

### Stilar

`stitch-assets/tailwind.css` är förbyggd. Om du lägger till nya Tailwind-klasser behöver
filen byggas om med Tailwind v3, med `*.html`, `_admin/*` och `stitch-assets/app.js` som
innehållskällor.

### Databas och funktioner

Nya tabeller, RPC:er och policyer läggs som migreringar i `supabase/migrations/`. Edge
Functions (`admin`, `teacher-file`) ligger i `supabase/functions/`. Driftsätt sajten och
`admin`-funktionen samtidigt, eftersom funktionen avvisar en äldre adminpanel som inte
klarar tvåstegsverifiering.

## Mer information

Se `CLAUDE.md` för detaljer om skolor, klasser, lektionspaket, säkerhet, lösenordsåterställning
och hantering av personuppgifter.
