
# UngEkonom – grafisk profil och skrivregler

Den här skillen sammanfattar UngEkonoms grafiska manual (utkast v0.1, oktober 2026). Manualen bygger på ungekonom.se och gäller för webb, presentationer, dokument, sociala medier och framtida produkter. Följ den strikt och avvik bara när användaren uttryckligen ber om det.

**Andra UngEkonom-skills:** ska du bygga en Google Slides-presentation, använd också `ungekonom-google-slides`, som har exakta layouter för 16:9. Reglerna här gäller överallt.

## 0. Arbetsgång

1. Ta reda på formatet: webb, presentation, dokument (A4), socialt inlägg (1:1 eller 9:16), affisch eller mejl. Läs avsnittet för formatet i kapitel 8.
2. Använd bara fakta som användaren gett eller som finns i deras material. Hitta aldrig på siffror som elever, skolor, intäkter eller resultat. Saknas en siffra: sätt in en platshållare på bärnstensyta, t.ex. `[Fyll i: antal elever]`, och lista platshållarna i svaret.
3. Bygg efter reglerna nedan och kör checklistan i kapitel 11 innan du levererar.

## 1. Identiteten på en sida

Fem saker gör att något ser ut att komma från UngEkonom:

1. **Logotyp:** blå rundad kvadrat med en stigande graflinje och en grön punkt. Ordbilden "UngEkonom" i mörk marinblå och taglinen EKONOMI FÖR LIVET i blått.
2. **Färg:** klarblått #2563EB bär varumärket. Grönt #10B981 betyder tillväxt. Resten är ljusa, svalt grå ytor och mörk marinblå text.
3. **Typografi:** Plus Jakarta Sans i alla roller. Rubriker i halvfet (600) med tight bokstavsavstånd.
4. **Form:** mjukt rundade hörn (12 px kontroller, 16 px kort), vita kort på ljusgrått, mycket svaga skuggor och nästan inga kantlinjer.
5. **Ton:** kunnig storasyster, inte bank. Rakt, konkret och uppmuntrande, med korta meningar och du-tilltal.

**Karaktär:** fintech-precision med en vänlig, ung ton. Formspråket kommer från nordiska bank- och fintechappar (rena ytor, blått som förtroendefärg, tydliga siffror), blandat med inslag från lärappar (XP, svit, quiz). Det ska kännas tryggt för föräldrar och lärare och lätt för en 17-åring. Målgruppen är unga 16–25 år. Innehållet är utbildning, inte rådgivning.

**Designprinciper**
- Tydlighet före dekoration. Varje sektion har eyebrow, rubrik och kort ingress, i den ordningen.
- Ett blått, många nyanser. Skapa hierarki med ljusa toner (#EFF6FF) och mörkare blått (#1E40AF), inte med fler kulörer.
- Mjuk geometri. Inga skarpa hörn. Radien växer med storleken: 8, 12, 16 och 24 px.
- Lugn yta, levande detalj. Rörelse och emoji bara i små, avgränsade punkter.
- Siffror ska gå att lita på. Exakta belopp, svensk formatering, inga överdrifter. Siffror får vara "hjältar" i stor, fet text.
- Igenkänningsmotiv: symbolens stigande linje med grön slutpunkt (kurva med punkt längst upp, ikonen `trending_up`).

## 2. Logotyp

Symbol + ordbild + tagline. Ändra aldrig form, proportioner eller färger.

**Anatomi (logotypens enheter, viewBox 225 × 48):** symbol 36 × 36 med hörnradie 10. Linjen är 3 tjock med rundade ändar. Ordbild 20 i ExtraBold (800), tagline 9,5 i SemiBold med 0,08 em spärrning. Texten börjar vid x = 73.

**SVG att återanvända.** Byt färgerna enligt tabellen. Bygg aldrig om formen.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 225 48" role="img" aria-label="UngEkonom">
  <rect x="2" y="6" width="36" height="36" rx="10" fill="{BG}"/>
  <path d="M12 28L18 20L23 25L28 16" stroke="{LINE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  <circle cx="28" cy="16" r="2.5" fill="{DOT}" stroke="{DOT_STROKE}" stroke-width="1.5"/>
  <text x="73" y="27" font-family="Plus Jakarta Sans, sans-serif" font-size="20" font-weight="800" fill="{WORD}" letter-spacing="-0.4">UngEkonom</text>
  <text x="73" y="38" font-family="Plus Jakarta Sans, sans-serif" font-size="9.5" font-weight="600" fill="{TAG}" letter-spacing="0.76">EKONOMI FÖR LIVET</text>
</svg>
```

| Version | BG | LINE | DOT | DOT_STROKE | WORD | TAG | Används |
|---|---|---|---|---|---|---|---|
| Primär | #2563EB | #FFFFFF | #10B981 | #FFFFFF | #0F172A | #2563EB | Ljus, lugn bakgrund |
| Negativ | #FFFFFF | #2563EB | #10B981 | #FFFFFF | #FFFFFF | #B4C5FF | Djupblått och CTA-banners |
| Svartvit | #0F172A | #FFFFFF | #0F172A | #FFFFFF | #0F172A | #0F172A | Svartvitt tryck, stämplar |
| Vit enfärg | #FFFFFF | #0F172A | #FFFFFF | #0F172A | #FFFFFF | #FFFFFF | Foton och mörka ytor |

- **Utan tagline:** viewBox `0 0 200 48`, ordbilden på y = 31, ingen tagline. Används under 40 px höjd.
- **Endast symbol:** viewBox `2 6 36 36`. För favicon, app-ikon, profilbild och sidfötter.
- Negativ, svartvit, vit och kortversionerna är förslag i manualen. Använd dem, men säg att de inte är fastställda om användaren frågar.
- **Frizon:** minst halva symbolens höjd fritt runt om.
- **Minsta storlek:** med tagline 40 px eller 12 mm hög, utan tagline 24 px eller 8 mm, symbol 16 px eller 5 mm.
- **Placering:** webb uppe till vänster i sidhuvudet, 32 px hög, länkad till startsidan. Presentation: hel logotyp på titelbilden, endast symbolen nere till vänster på övriga bilder. Dokument: hel logotyp 40 mm bred på försättsbladet, kortversion 25 mm i sidhuvudet.
- **Förbjudet:** färgversionen på blått, att töja eller trycka ihop logotypen, andra färger (även från paletten), rotation, skugga, glöd, kontur, placering på oroliga bilder eller färgstarka gradienter, och ikoner intill logotypen.
- Känd brist: logo.svg har ordbilden som `<text>`, så den kan visas i fel typsnitt som `<img>`. Konvertera till konturer när det går (lucka L1).

## 3. Färger – använd endast dessa

| Roll | HEX | Användning |
|---|---|---|
| Varumärkesblå | #2563EB | Logotyp, primärknappar, diagramlinjer, fokusring. Vit text på den: 5,2:1 |
| Djupblå | #1E40AF | Hover, aktiv meny, mörka banners, titelbilder |
| Textblå | #004AC6 | Länkar, eyebrows, badgetext, ikoner på ljus yta |
| Blå ton | #EFF6FF | Badges, ikonplattor, infopaneler, faktarutor |
| Ljusblå | #B4C5FF | Text på djupblått, streckade ramar ("kommer snart") |
| Blå linje | #DBE1FF | Kantlinje på framhävda kort |
| Tillväxtgrön | #10B981 | Logotypens punkt, ikoner, diagram. **Aldrig text** |
| Mörkgrön | #006C4A | Grön text, positiva belopp, bockar, framgång |
| Grön ton | #ECFDF5 | Gröna badges, ikonplattor, framhävt resultatkort |
| Mintgrön | #85F8C4 | Statusprick på djupblått |
| Bärnsten ton | #FEF3C7 | Budgetspåret, steg 3, svitnotis, varningsruta, platshållare |
| Bärnsten text | #B45309 | Text och ikon på bärnstenston, varningar |
| Bärnsten mörk | #92400E | Liten text på bärnstenston |
| Bärnsten ikon | #D97706 | Ikoner, diagramserie 3. **Aldrig text** |
| Bläck | #0F172A | Rubriker, brödtext, ordbilden |
| Skiffer | #475569 | Ingresser, beskrivningar, sekundär text |
| Dämpad | #64748B | Liten text och metadata (4,8:1) |
| Silver | #94A3B8 | Ikoner i vila, separatorer. **Aldrig liten text** |
| Linje | #E2E8F0 | Kantlinjer, diagramrutnät |
| Grå yta | #F3F4F6 | Alternerande sektioner, kortens fotlist, tabellrubrik |
| Sidbakgrund | #F9FAFB | Sidans grundbakgrund |
| Vit | #FFFFFF | Kort, sidhuvud, sidfot, text på blått |
| Fel | #DC2626 | Felmeddelanden (bakgrund #FEE2E2) |

**Använd inte** Material 3-arvet: lavendel #EAEDFF och #F2F3FF (byt till #F3F4F6 och #F9FAFB), #434655 (byt till #475569) och #131B2E (byt till #0F172A). Inte heller #0B4DFF, lime eller andra färger utanför tabellen.

**Proportioner:** ljusa ytor cirka 58 %, kort 20 %, text 12 %, blått högst cirka 10 %, grönt och bärnsten tillsammans högst 5 %.

**Godkända textkombinationer (WCAG, minst 4,5:1):** #0F172A, #475569 eller #004AC6 på vitt, #F9FAFB eller #EFF6FF. #64748B på vitt. Vitt på #2563EB eller #1E40AF. #006C4A på vitt eller #ECFDF5. #B45309 (minst 12 px halvfet) eller #92400E på #FEF3C7. #DC2626 på vitt.

**Kategorifärger:** blå är standard, grön är tillväxt eller special, bärnsten är budget, neutral (#F3F4F6 med #475569) är övrigt. Stegkort numreras i ordningen blå, grön, bärnsten.

**Gradienter, bara två:** glöden bakom hero (#EFF6FF → transparent, mjuk oskärpa) och CTA-gradienten (#1E40AF → #004AC6 → #2563EB, diagonal). Den sistnämnda får användas på titelbilder, CTA-banners och stories. Inga andra gradienter, inga regnbågar.

## 4. Typografi

- **Plus Jakarta Sans** i alla roller (fri licens, finns på Google Fonts). Reserv på webb: `system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`. Reserv i Office: Arial. Inga andra typsnitt.
- Vikter: 400 brödtext, 500 bildtext och betonad text, 600 rubriker och knappar, 700 display och siffror, 800 **endast** i logotypen.

| Nivå (webb) | Storlek / radhöjd | Vikt | Spärrning |
|---|---|---|---|
| Hero H1 (startsida) | 40 → 44 px, 1,15 | 600 | −0,025 em |
| Display H1 (undersidor) | 36/41 px | 700 | −0,03 em |
| H2 sektionsrubrik | 28/34 px | 600 | −0,025 em |
| H3 underrubrik | 22/28 px | 600 | −0,02 em |
| H4 kortrubrik | 18/24 px | 600 | −0,015 em |
| Brödtext | 15/23 px | 400 | 0 |
| Betonad brödtext | 15/23 px | 500 | 0 |
| Etikett, knapp, meny | 13/18 px | 600 | +0,01 em |
| Eyebrow | 13/18 px, VERSALER | 600 | +0,05 em |
| Bildtext, metadata | 12/16 px | 500 | 0 |
| Statistiksiffra | 36/41 px | 700 | 0 |

- Radavstånd: rubriker cirka 1,2, brödtext 1,53, ingress i hero 1,625. Löptext högst cirka 70 tecken per rad (42rem).
- Ju större text, desto tightare spärrning. Spärra aldrig gemener.
- **Tryck:** brödtext 10/14 pt, H1 28 pt, H2 18 pt, H3 13 pt halvfet, bildtext 8 pt. Undvik vikt 400 under 8 pt.

## 5. Layout, avstånd och form

- **Webb:** container max 1140 px, centrerad, 24 px sidmarginal. Kortrutnät 1 kolumn på mobil, 2 från 768 px och 3 från 1024 px, aldrig fler än 4, mellanrum 24 px. Delade sektioner 6 + 6 av 12 kolumner.
- **Sektionsrytm:** sidhuvud 80 px (vitt 90 % med oskärpa) → hero → statistikband → innehåll → avslutande CTA-banner → sidfot (vit, 1 px linje upptill). Sektioner har 64 px vertikal luft på mobil och 96 px från 768 px. Bakgrunden växlar mellan #F9FAFB och #F3F4F6, utan avdelare.
- **Avståndsskala (4 px-bas, använd bara dessa):** 4, 8, 12, 16, 20, 24, 32, 48, 64, 96 px.
- **Radier:** 8 px mini-kort, 12 px knappar, fält och ikonplattor, 16 px kort, 24 px stora banners, helt rund för badges.
- **Skuggor:** vilande kort `0 1px 2px rgba(0,0,0,.05)`. Hover en nivå mer (shadow-md). Flytande notiser och CTA-banner shadow-lg/xl. Sidhuvud `0 1px 8px rgba(15,23,42,.04)`.
- **Linjer:** sparsamt, 1 px #E2E8F0. Kort avgränsas med skugga, inte ram. Där skugga inte går (Slides, Word) används en tunn ram 0,75 pt #E2E8F0.
- **Responsivt:** mobil först, brytpunkter 640, 768 och 1024 px. Knappar i fullbredd under 640 px. Tryckytor minst 44 × 44 px.
- Centrera bara hero och CTA. Allt annat är vänsterställt.

## 6. Komponenter

- **Primärknapp:** bakgrund #2563EB, vit text 13 px halvfet, 12 px radie. Hover #1E40AF och skala 1,01, aktiv skala 0,99, fokus 2 px ring #2563EB med 2 px luft, inaktiv #E2E8F0 med text #64748B. **En primärknapp per vy.**
- **Sekundärknapp:** vit, text #0F172A, shadow-sm, hover #F3F4F6. **Textlänk:** #004AC6, understruken vid hovring.
- **Knappstorlekar:** liten 8/16 px luft (sidhuvud, hero), mellan 14/24 px (innehåll), stor 16/32 px (bara avslutande CTA). Ikon 16–18 px efter texten för "framåt" och före texten för kategori.
- **Spårkort:** badge och ikon upptill, grå fotlist (#F3F4F6) med metadata och åtgärd.
- **Stegkort:** numrerad platta 48 px med 12 px radie, blå → grön → bärnsten.
- **Infopanel:** tonad blå yta (#EFF6FF) utan skugga, för målgruppsspecifika uppmaningar.
- **Dragspel (FAQ):** kort med `<details>`, 20 px inre luft, pil till höger som roteras.
- **Badge:** 12 px halvfet, 4/10 px luft, helt rund. **Eyebrow:** versaler, 13 px halvfet, #004AC6, valfri ikon 18 px före, alltid direkt ovanför en rubrik.
- **Fält:** vit bakgrund, 1 px #E2E8F0, 12 px radie, 12/16 px luft, etikett ovanför i 13 px halvfet #0F172A. Fokus 2 px ring #2563EB. Fel: röd ram och meddelande med ikon under fältet.
- **Tabell:** rubrikrad #F3F4F6 med 12 px versaler, celler 12/16 px, 1 px #E2E8F0 mellan rader, siffror högerställda.
- **Informationsruta:** tonad yta, ikon och text, 12 px radie. Info blå, framgång grön, varning bärnsten, fel röd.
- **Dialog:** vitt kort, 16 px radie, stor skugga, bakgrund #0F172A på 35 %. Primär åtgärd till höger.
- **Flytande notis (gamification, t.ex. "+45 XP tjänade"):** bara i produktbilder och i appen, aldrig i löptext.

## 7. Bildspråk, ikoner och diagram

- **Foto:** ljusa, naturliga miljöer i Sverige, riktiga unga 16–25 år, dagsljus, mobil och dator i användning, gärna blå eller gröna detaljer. Tätt beskuret, 16:9 eller 4:3. **Aldrig** stockfoton med kostymer, sedelbuntar eller guldtackor, kraftiga filter, mörka eller mättade bilder, eller AI-bilder som föreställer verkliga elever eller skolor.
- **Ikoner:** Material Symbols Outlined, vikt 400, ofylld. 14–16 px i text och knappar, 18 px i eyebrows, 20–24 px i kort, 28–32 px i ikonplattor. Står i en tonad platta (12 px radie) i samma färgfamilj eller fritt i text. Kompletterar alltid en textetikett. Ensamma ikoner får `aria-label`. Vanliga: `school`, `trending_up`, `account_balance_wallet`, `pie_chart`, `savings`, `schedule`, `arrow_forward`, `check_circle`.
- **Diagram:** huvudserie #2563EB, 3,5 px, rundade ändar, ljus gradient under och markerad slutpunkt. Jämförelseserie som grå yta. Rutnät 1 px #E2E8F0. Serieordning: #2563EB, #10B981, #D97706, #94A3B8. Inga 3D-effekter.
- **Emoji:** bara i hero-detaljen, i gamification och i sociala mediers bildtexter. Aldrig i rubriker, brödtext, knappar, dokument, grafik eller material till skolor och partner.
- **Dekor:** blå glöd bakom hero, en grön kvartscirkel (10 %) i hörnet på framhävda kort, vita och gröna oskarpa cirklar i CTA-bannern, streckad ram #B4C5FF för "kommer snart".

## 8. Format

**Presentation 16:9.** Titelbild med CTA-gradient eller djupblått, negativ logotyp uppe till vänster, eyebrow och rubrik nere till vänster. Innehållsbild med ljus bakgrund, eyebrow och H2 uppe till vänster, högst tre kort per bild, symbol och sidnummer i sidfoten. Rubrik 1 40 pt halvfet, rubrik 2 28 pt, brödtext 18–20 pt #475569, eyebrow 12 pt versaler #004AC6, marginal 6 % av bildbredden. För Google Slides: följ `ungekonom-google-slides`.

**Dokument och rapport (A4).** Endast vit sida. Rubrik 1 24 pt halvfet, rubrik 2 16 pt halvfet, brödtext 10 pt med radavstånd 1,4 i #0F172A, eyebrow 8 pt versaler #004AC6. Marginaler 25 mm på sidorna och 20 mm upptill och nedtill. Försättsblad med hel logotyp 40 mm bred, sidhuvud med kortversion 25 mm. Faktarutor i #EFF6FF: en siffra plus en mening. Sidfot med kontakt (ungekonom.se · hej@ungekonom.se) och sidnummer.

**Socialt inlägg 1:1.** En siffra eller ett påstående, glöden upptill, kategoripill, kortversion av logotypen nederst. Emoji får förekomma i bildtexten, inte i grafiken.

**Story 9:16.** CTA-gradient, negativ logotyp, en uppmaning. Håll 250 px fritt upptill och nedtill.

**Webb och landningssida.** Ordning: hero → bevis (siffror) → innehåll i kort → hur det fungerar → målgruppspanel → avslutande CTA. Undersidor: eyebrow, H1 i display-storlek, ingress på högst två rader, sedan kort. Använd sidhuvud och sidfot oförändrade. En primärknapp per vy.

**Affisch och flyer.** Vit eller ljusgrå bakgrund, en stor rubrik, en siffra, en QR-kod i ett vitt kort med 16 px radie. Logotyp nere till vänster.

**App och plattform.** Samma tokens. Gamification (XP, svit, diplom) får använda bärnsten och emoji mer fritt. Mörkt läge finns inte ännu.

## 9. Skrivregler

Grunden är Språkrådets Svenska skrivregler.

**De tio viktigaste**
1. Skriv alltid **UngEkonom** med versalt U och E. Genitiv: UngEkonoms. Aldrig "Ungekonom", "Ung Ekonom" eller "UngEkonom's".
2. Meningsversal överallt: "Fonder och indexfonder", inte "Fonder & Indexfonder".
3. Ingen punkt i rubriker, knappar, menyer eller badges.
4. Tankstreck (–) med mellanslag för paus. Utan mellanslag i intervall: 16–25 år. Aldrig långt tankstreck (—) och aldrig bindestreck i intervall.
5. Siffror: 1 500 kr, 7,5 %, 13 oktober 2026, kl. 14.30.
6. & bara i rubriker, menyer och etiketter. I löptext skriver du "och".
7. Knappar börjar med ett verb: "Skapa gratis konto", aldrig "Klicka här".
8. Du-tilltal, "vi" om UngEkonom, korta meningar och högst ett utropstecken per vy.
9. Svenska ord före engelska: "ämnen", inte "curriculum". "fallstudier", "fintechbolag", "mejla".
10. Emoji bara i hero-detaljen, gamification och sociala medier.

**Tecken**
- Minus: −1 200 kr (U+2212). Plus efter talet för "fler än" (70+ elever), före talet för ökning (+45 XP).
- Snedstreck för "per": 1 500 kr/mån. Mittpunkt (·) med mellanslag mellan korta metadata, inte i löptext: "4 quiz · Certifiering".
- Svenska citattecken ”…” (samma tecken på båda sidor). Typografisk apostrof ’. Ellips … som ett tecken.
- Inga textpilar (→). Använd ikonen `arrow_forward` efter texten, `arrow_back` före "Tillbaka" och `open_in_new` för externa länkar.
- © bara i sidfot och kolofon ("© 2026 UngEkonom"). Inga ® eller ™. ♥ bara i sidfotsraden ("Byggd med ♥ i Sverige").

**Siffror, datum och mått**
- Fast mellanslag i tusental från fyra siffror (1 500, 503 933), före % (100 %) och före kr. Decimalkomma.
- Belopp i hela kronor när det går, "kr" efter. Aldrig "1500:-" eller "SEK 1 500" (SEK bara i tabeller med flera valutor).
- Datum i löptext "13 oktober 2026", i tabeller "2026-10-13". Klockslag "kl. 14.30", intervall "14.00–15.30".
- Mellanslag före enheten: 5 min, 25 år, 40 mm. Siffror i UI och statistik. I löptext skrivs ett till tolv med bokstäver när det inte finns någon enhet.
- Numrerade listor: "1. Aktier".

**Förkortningar:** versaler utan punkter (ISK, CSN, XP). Skriv ut begreppet första gången: "investeringssparkonto (ISK)". CSN och CV behöver ingen förklaring. Böjning med kolon: ISK:n, CSN:s. Undvik t.ex. och bl.a. i UI, men kl. är tillåtet. Domän och e-post i gemener: ungekonom.se, hej@ungekonom.se.

**Versaler och betoning:** meny högst tre ord, knappar högst fyra ord med verbet först. Eyebrows skrivs med meningsversal i källan och görs versala med CSS. Fetstil bara på siffror och nyckelord, högst ett par per stycke. Ingen kursiv i UI. Understrykning bara på länkar vid hovring.

**Ton:** informell men kunnig. Konkreta exempel från ungas vardag (bussen, CSN, studentbudget). Lätt självironi men aldrig nedlåtande. Ansvarsfull: utbildning, inte rådgivning.
- Meningar högst cirka 20 ord, en tanke per mening.
- Rubriker är ett löfte eller en fråga, 3–8 ord. Ingressen är en till två meningar om nyttan.
- Bildtext och metadata är fragment utan punkt, avgränsade med ·.
- CTA: verb + objekt + eventuellt "gratis".

| Situation | Mönster | Exempel |
|---|---|---|
| Instruktion | Imperativ, ett steg i taget | Välj ett spår och gör startquizet. |
| Information | Saklig | Alla lektioner är kostnadsfria. |
| Varning | Vad som händer + vad du gör | Historisk avkastning är ingen garanti. Sprid dina risker. |
| Fel | Vad som är fel + hur det rättas | Lösenordet måste ha minst 8 tecken. |
| Bekräftelse | Resultat i perfekt | Ditt konto är skapat. |

**Ansvarsfriskrivning:** allt innehåll om sparande, investeringar, ränta eller avkastning ska ha texten "Utbildning, inte finansiell rådgivning".

**Rätt och fel**
- Rätt: "Spara 1 500 kr/mån i 15 år, så kan det bli cirka 504 000 kr vid 7 % i snitt per år." Fel: "Spara 1500kr/mån i 15 år = 503.933 SEK!!! 🚀"
- Rätt: "Gästföreläsning för gymnasiet, 13 oktober kl. 10.00–11.30". Fel: "Gästföreläsning För Gymnasiet, 13/10 10:00-11:30."

## 10. Design tokens (kod)

CSS-variabler har prefixet `--ue-`, och namnen beskriver roller, inte färger (`color.text.secondary`, inte `color.slate.600`). Sajten använder Tailwind med egna klassnamn.

```css
:root {
  --ue-color-brand-primary: #2563EB;        /* primary-container */
  --ue-color-brand-primary-strong: #1E40AF; /* primary-deep */
  --ue-color-brand-primary-text: #004AC6;   /* primary */
  --ue-color-brand-primary-tint: #EFF6FF;   /* primary-tint */
  --ue-color-brand-secondary: #10B981;      /* positive-spruce */
  --ue-color-brand-secondary-text: #006C4A; /* secondary */
  --ue-color-accent-tint: #FEF3C7;
  --ue-color-accent-text: #B45309;
  --ue-color-text-primary: #0F172A;
  --ue-color-text-secondary: #475569;
  --ue-color-text-muted: #64748B;
  --ue-color-border-subtle: #E2E8F0;
  --ue-color-surface-subdued: #F3F4F6;
  --ue-color-background-default: #F9FAFB;   /* bg-root */
  --ue-color-surface-card: #FFFFFF;
  --ue-color-critical: #DC2626;
  --ue-font-family: "Plus Jakarta Sans", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --ue-radius-sm: 8px; --ue-radius-control: 12px; --ue-radius-card: 16px; --ue-radius-hero: 24px;
  --ue-shadow-card: 0 1px 2px rgba(0,0,0,.05);
  --ue-spacing-6: 24px;
}
```

Tailwind-klasser på sajten: `bg-primary-container`, `hover:bg-primary-deep`, `text-on-primary`, `text-primary`, `bg-primary-tint`, `text-secondary`, `text-text-primary`, `text-text-secondary`, `bg-bg-root`, `bg-surface-card`, `bg-surface-subdued`, `font-headline-1` (H2), `font-body-regular`, `font-label-md`, `font-caption-micro`, `rounded-xl` (12 px), `rounded-2xl` (16 px), `shadow-sm`.

## 11. Checklista före leverans

- [ ] Logotypen i originalform, rätt version för bakgrunden, med frizon och inte töjd
- [ ] Bara Plus Jakarta Sans (reserv Arial), ExtraBold bara i logotypen
- [ ] Bara färger från kapitel 3. #10B981, #D97706 och #94A3B8 aldrig som text
- [ ] All text minst 4,5:1 i kontrast
- [ ] Varje sektion eller bild: eyebrow → rubrik → ingress. En primärknapp per vy
- [ ] Rundade hörn enligt skalan, mjuka skuggor, inga tjocka ramar eller skarpa hörn
- [ ] "UngEkonom" stavat rätt överallt
- [ ] Meningsversal och ingen punkt i rubriker, knappar, menyer och badges
- [ ] Tankstreck i intervall och pauser, svensk sifferformatering (1 500 kr, 7,5 %)
- [ ] Förkortningar förklarade första gången, inga onödiga engelska ord
- [ ] Högst ett utropstecken per vy, emoji bara där det är tillåtet
- [ ] "Utbildning, inte finansiell rådgivning" på innehåll om sparande och investeringar
- [ ] Inga påhittade siffror. Alla platshållare listade för användaren

## 12. Öppna frågor i manualen

Säg det till användaren om något av detta påverkar uppgiften, och följ förslaget tills vidare:
- Positionering och kärnvärden är inte fastställda. Sajten antyder: oberoende, kostnadsfritt, för unga 16–25 år, utbildning och inte rådgivning.
- Logotypversionerna (negativ, svartvit, vit, kortversion), mallarna för tryck och formatmallarna är förslag.
- Skrivsätt som inte är beslutade: "svit" eller "streak" (förslag: svit), "i dag" eller "idag" (förslag: i dag), och % med eller utan mellanslag (förslag: med).
- CMYK- och Pantone-värden, telefonnummer, postadress och organisationsnummer saknas. Hitta inte på dem.
- Mörkt läge finns inte.