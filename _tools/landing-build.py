import re
# INAKTUELLT: index.html har ändrats direkt efter att mallen skrevs (hero, Problemet-kortet, texter enligt
# språkmanualen). Kör inte skriptet utan att först föra in de ändringarna, annars skrivs startsidan tillbaka.
# Bygger startsidan (index.html) och utkasten i utkast/landing/ från samma mall.
# Kör från repots rot: python3 _tools/landing-build.py
import sys, os
root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U='M187,297H320V545A62,64 0 0 0 444,545V462A158,165 0 0 1 602,297H838L773,408H622A67,67 0 0 0 555,475V545A184,176 0 0 1 187,545Z'
E='M458,720A207,207 0 0 0 578,545V523A65,65 0 0 1 643,458H815L752,560H632A25,25 0 0 0 632,610H837L772,720Z'
T = {
 'ember': dict(name='Ember', mark=('#FFB070','#FF7A30','#E0360F'), hint='Rör partiklarna · klicka för att spränga', icon='local_fire_department'),
 'obsidian': dict(name='Obsidian', mark=('#FFFFFF','#D7DBE2','#8B93A1'), hint='Rör musen · klicka för en våg', icon='diamond'),
 'ungekonom': dict(name='UngEkonom', mark=('#2563EB','#2563EB','#1E40AF'), hint='Rör partiklarna · klicka för att spränga', icon='trending_up'),
}
def brand(t):
    a,b,c = T[t]['mark']
    return f'''<svg viewBox="170 280 690 460" aria-hidden="true"><defs><linearGradient id="bm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs><path d="{U}" fill="url(#bm)"/><path d="{E}" fill="url(#bm)"/></svg>'''
def slot(t):
    if t == 'ungekonom_svg':
        return f'''
        <svg viewBox="170 280 690 460" aria-hidden="true" style="filter:drop-shadow(0 30px 50px rgba(30,64,175,.28))">
          <defs>
            <linearGradient id="og" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563EB"/><stop offset=".5" stop-color="#2563EB"/><stop offset="1" stop-color="#1E40AF"/></linearGradient>
            <linearGradient id="os" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
            <clipPath id="oc"><path d="{U}"/><path d="{E}"/></clipPath>
          </defs>
          <path d="{U}" fill="url(#og)"/><path d="{E}" fill="url(#og)"/>
          <g clip-path="url(#oc)"><rect data-sheen transform="skewX(-16)" x="-300" y="280" width="240" height="460" fill="url(#os)" opacity=".35"/></g>
        </svg>'''
    if t != 'obsidian': return ''
    return f'''
        <svg viewBox="170 280 690 460" aria-hidden="true" style="filter:drop-shadow(0 30px 60px rgba(0,0,0,.6))">
          <defs>
            <linearGradient id="og" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#D7DBE2"/><stop offset="1" stop-color="#6B7280"/></linearGradient>
            <linearGradient id="os" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
            <clipPath id="oc"><path d="{U}"/><path d="{E}"/></clipPath>
          </defs>
          <path d="{U}" fill="url(#og)"/><path d="{E}" fill="url(#og)"/>
          <g clip-path="url(#oc)"><rect data-sheen transform="skewX(-16)" x="-300" y="280" width="240" height="460" fill="url(#os)" opacity=".55"/></g>
        </svg>'''

def page(t):
    n = T[t]['name']
    return f'''<!DOCTYPE html>
<html lang="sv" class="no-js">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="robots" content="noindex"/>
<title>UngEkonom – landning {n}</title>
<meta name="description" content="Korta, gratis lektioner i privatekonomi för dig som är 16–25 år, och ett färdigt lektionspaket för lärare."/>
<link rel="icon" href="../../stitch-assets/logo.svg"/>
<link rel="stylesheet" href="../../stitch-assets/fonts.css"/>
<link rel="stylesheet" href="landing.css?v=13"/>
<script src="../../stitch-assets/vendor/lenis.min.js"></script>
<script defer src="landing.js?v=10"></script>
</head>
<body data-theme="{t}">
<div class="progress" aria-hidden="true"></div>

<header class="hdr">
  <div class="wrap">
    <a class="brand" href="#top" aria-label="UngEkonom, till toppen">{brand(t)}<span>UngEkonom</span></a>
    <nav class="nav" aria-label="Huvudmeny">
      <a href="#caset">Problemet</a>
      <a href="#plattformen">Plattformen</a>
      <a href="#partners">Vilka står bakom</a>
      <a href="../../kurser.html">Lektioner</a>
    </nav>
    <div class="hdr-right">
      <a class="btn btn-ghost hdr-student" href="../../auth.html?mode=register"><span class="icon" aria-hidden="true">school</span><span>Skapa konto<span class="hdr-lg"> som elev</span></span></a>
      <a class="btn btn-primary" href="mailto:hej@ungekonom.se?subject=Demo%20av%20UngEkonom%20f%C3%B6r%20l%C3%A4rare&amp;body=Hej!%20Jag%20vill%20g%C3%A4rna%20se%20en%20demo%20av%20UngEkonom.%0A%0ANamn%3A%20%0ASkola%3A%20%0AKlass%20och%20%C3%A4mne%3A%20"><span class="icon hdr-lg-i" aria-hidden="true">co_present</span><span>Begär demo<span class="hdr-lg"> för lärare</span></span></a>
    </div>
  </div>
</header>

<main id="top">
  <!-- 1. Hero: interaktivt märke och problemet i en mening -->
  <section class="hero" aria-labelledby="hero-title">
    <canvas class="hero-bg" aria-hidden="true"></canvas>
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <p class="eyebrow" data-reveal><span class="dot"></span>Privatekonomi för 16–25 år</p>
        <h1 class="h1 split" id="hero-title">Pengar borde vara ett skolämne. <span class="grad-text">Nu är det det.</span></h1>
        <p class="lead" data-reveal style="--i:3">Korta lektioner om budget, sparande och aktier, med quiz efter varje. Gratis för elever och ett färdigt lektionspaket för lärare.</p>
        <div class="hero-actions" data-reveal style="--i:4">
          <a class="btn btn-primary" href="../../auth.html?mode=register">Börja gratis<span class="icon" aria-hidden="true">arrow_forward</span></a>
          <a class="btn btn-ghost" href="#plattformen" data-tab-go="larare"><span class="icon" aria-hidden="true">co_present</span>Jag är lärare</a>
        </div>
        <ul class="hero-meta" data-reveal style="--i:5">
          <li><span class="icon" aria-hidden="true">check_circle</span>Gratis och utan reklam</li>
          <li><span class="icon" aria-hidden="true">check_circle</span>Utbildning, inte finansiell rådgivning</li>
        </ul>
      </div>
      <div class="hero-visual" data-reveal style="--i:2">
        <div class="logo-slot" tabindex="0" role="img" aria-label="UE-märket i {n}-stil. Interaktivt: rör pekaren över det eller tryck Enter.">{slot(t)}
        </div>
        <span class="logo-hint" aria-hidden="true"><span class="icon">touch_app</span>{T[t]['hint']}</span>
      </div>
    </div>
    <a class="scroll-cue" href="#caset" aria-label="Scrolla till problemet"><i></i>Scrolla</a>
  </section>

  <!-- Caset: problemet i ett räkneexempel -->
  <section class="section" id="caset" aria-labelledby="case-title" style="padding-top:40px">
    <div class="wrap">
      <div class="sec-head">
        <p class="eyebrow" data-reveal><span class="dot"></span>Problemet</p>
        <h2 class="h2 split" id="case-title">Varje år du väntar kostar pengar</h2>
        <p class="lead" data-reveal>Samma 1 000 kr i månaden och 7 % i snitt per år. Dra i reglaget och se vad tio års försprång gör vid 65.</p>
      </div>
      <div class="case" data-reveal>
        <div class="case-grid">
          <div class="case-ctrl">
            <label class="case-q" for="age">När börjar du spara?</label>
            <div class="age"><b data-age>18</b><span>år</span></div>
            <input class="range" id="age" type="range" min="16" max="40" step="1" value="18" aria-describedby="case-cost"/>
            <div class="range-scale" aria-hidden="true"><span>16 år</span><span>40 år</span></div>
            <div class="case-out" aria-live="polite">
              <div class="kpi hot"><small>Börjar vid <span data-lbl-a>18</span></small><b data-kpi-a>–</b></div>
              <div class="kpi"><small>Börjar vid <span data-lbl-b>28</span></small><b data-kpi-b>–</b></div>
            </div>
            <p class="case-cost" id="case-cost" data-cost></p>
          </div>
          <div class="case-chart">
            <div class="chart-legend" aria-hidden="true"><span><i></i>Du börjar nu</span><span><i class="b"></i>Du väntar tio år</span></div>
            <svg viewBox="0 -12 600 300" role="img" aria-label="Diagram: sparandet växer från startåldern till 65 år, med och utan tio års väntan">
              <defs><linearGradient id="ca" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--accent);stop-opacity:.32"/><stop offset="1" style="stop-color:var(--accent);stop-opacity:0"/></linearGradient></defs>
              <g style="stroke:var(--line)" stroke-width="1"><line x1="0" x2="600" y1="0" y2="0"/><line x1="0" x2="600" y1="70" y2="70"/><line x1="0" x2="600" y1="140" y2="140"/><line x1="0" x2="600" y1="210" y2="210"/><line x1="0" x2="600" y1="280" y2="280"/></g>
              <path data-area fill="url(#ca)"/>
              <path data-line-b fill="none" style="stroke:var(--muted)" stroke-width="2.5" stroke-dasharray="6 7" stroke-linecap="round" opacity=".8"/>
              <path data-line-a fill="none" style="stroke:var(--accent)" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
              <circle data-dot-b cx="600" r="5" style="fill:var(--muted)"/>
              <circle data-dot-a cx="600" r="7" style="fill:var(--accent);stroke:var(--bg);stroke-width:3"/>
              <g style="fill:var(--muted)" font-size="12" font-weight="600"><text x="0" y="300">16 år</text><text x="171" y="300">30 år</text><text x="355" y="300" text-anchor="middle">45 år</text><text x="600" y="300" text-anchor="end">65 år</text></g>
            </svg>
          </div>
        </div>
        <p class="disclaimer">Räkneexempel med 7 % genomsnittlig avkastning per år, utan avgifter och skatt. Historisk avkastning är ingen garanti. Utbildning, inte finansiell rådgivning.</p>
      </div>
    </div>
  </section>

  <!-- 2. Plattformen för elever och lärare -->
  <section class="section" id="plattformen" aria-labelledby="plat-title">
    <div class="wrap">
      <div class="sec-head center">
        <p class="eyebrow" data-reveal><span class="dot"></span>Plattformen</p>
        <h2 class="h2 split" id="plat-title">Interaktivt för eleven. Tidsbesparande för läraren.</h2>
        <p class="lead" data-reveal>En plattform med två vyer. Eleven lär sig i sin egen takt, och läraren ser hela klassen utan att rätta en enda uppgift.</p>
        <div class="switch" role="tablist" aria-label="Visa plattformen för" data-reveal>
          <span class="pill" aria-hidden="true"></span>
          <button type="button" role="tab" id="tab-elev" data-tab="elev" aria-selected="true" aria-controls="p-elev"><span class="icon" aria-hidden="true">school</span>För elever</button>
          <button type="button" role="tab" id="tab-larare" data-tab="larare" aria-selected="false" aria-controls="p-larare" tabindex="-1"><span class="icon" aria-hidden="true">co_present</span>För lärare</button>
        </div>
      </div>

      <div class="panels">
        <div class="panel" id="p-elev" role="tabpanel" aria-labelledby="tab-elev">
          <div>
            <ul class="feat" data-stagger>
              <li><span class="ic"><span class="icon" aria-hidden="true">schedule</span></span><div><b>Fem minuter per lektion</b><span>Korta steg som passar bussen hem eller en håltimme</span></div></li>
              <li><span class="ic"><span class="icon" aria-hidden="true">quiz</span></span><div><b>Quiz efter varje lektion</b><span>Du ser direkt vad du har förstått och vad du ska repetera</span></div></li>
              <li><span class="ic"><span class="icon" aria-hidden="true">emoji_events</span></span><div><b>XP, topplista och tävlingar</b><span>Varje rätt svar ger XP, och med dem deltar du automatiskt i våra tävlingar</span></div></li>
            </ul>
          </div>
          <div class="demo" data-quiz data-reveal>
            <div class="demo-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span data-qbar-title>Lektion 3 · Ränta på ränta</span><span class="demo-tag">Testa</span></div>
            <div class="demo-body views">
              <div class="view" data-view="quiz">
                <div class="q-step"><span data-qstep>Fråga 1 av 2</span><span class="q-score"><span class="icon" aria-hidden="true">bolt</span><span data-qxp>0</span> XP</span></div>
                <div class="q-bar" aria-hidden="true"><i></i></div>
                <p class="q-title" id="q-title" data-qtitle></p>
                <div class="q-opts" role="group" aria-labelledby="q-title" data-qopts></div>
                <p class="q-fb" data-fb aria-live="polite">Välj ett svar.</p>
                <button type="button" class="btn btn-primary q-next" data-qnext hidden><span data-qnext-label>Nästa fråga</span><span class="icon" aria-hidden="true">arrow_forward</span></button>
                <span class="xp" aria-hidden="true">+45 XP</span>
              </div>
              <div class="view" data-view="lb" hidden>
                <div class="lb-head">
                  <div><b>Topplistan på din skola</b><small>Den här veckan</small></div>
                  <span class="lb-gain" data-lb-gain>+90 XP</span>
                </div>
                <ol class="lb" data-lb aria-live="polite"></ol>
                <p class="lb-note"><span class="icon" aria-hidden="true">emoji_events</span><span>Med varje rätt svar får du XP – och med den deltar du automatiskt i våra tävlingar.</span></p>
                <button type="button" class="q-reset" data-qrestart><span class="icon" aria-hidden="true">replay</span>Gör om quizet</button>
              </div>
            </div>
          </div>
        </div>

        <div class="panel" id="p-larare" role="tabpanel" aria-labelledby="tab-larare" hidden>
          <div>
            <ul class="feat">
              <li><span class="ic"><span class="icon" aria-hidden="true">download</span></span><div><b>Färdig lektion att ladda ner</b><span>Lektioner, quiz och lärarfil, klart att använda i morgon</span></div></li>
              <li><span class="ic"><span class="icon" aria-hidden="true">notifications_active</span></span><div><b>Push till den som halkar efter</b><span>Se vem som behöver hjälp och skicka en påminnelse med ett klick</span></div></li>
              <li><span class="ic"><span class="icon" aria-hidden="true">grading</span></span><div><b>Betygsätt i samma vy</b><span>Quizen rättas automatiskt, du sätter betyget direkt i listan</span></div></li>
            </ul>
            <span class="time-badge"><span class="icon" aria-hidden="true">timer</span>Ingen rättning – mer tid för undervisningen</span>
          </div>
          <div class="demo-wrap">
          <div class="demo" data-teacher>
            <div class="demo-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span data-tbar-title>Lärarvy · Ek 2b</span><span class="demo-tag">Testa</span></div>
            <div class="demo-body">
             <div class="views">
             <div class="view" data-tview="class">
              <div class="t-top">
                <div class="t-class">Ek 2b<small>Lektionspaket · 5 lektioner</small></div>
                <div class="code"><span data-code>EK2B-4KQ9TZ</span><button type="button" data-newcode><span class="icon" aria-hidden="true">autorenew</span>Ny kod</button></div>
              </div>
              <div class="t-tools">
                <button type="button" class="tool" data-pushall><span class="icon" aria-hidden="true">notifications_active</span><span data-pushall-label>Pusha 2 som behöver hjälp</span></button>
              </div>
              <div class="t-headrow" aria-hidden="true"><span></span><span>Elev</span><span>Framsteg</span><span></span><span>Betyg</span></div>
              <div class="t-rows">
                <div class="t-row" data-name="Alva L."><span class="t-av">AL</span><span class="t-name">Alva L.</span><span class="t-p"><span class="t-prog"><i data-w="100%"></i></span><span class="t-ok">5/5</span></span><span class="t-act"></span><select class="t-grade" aria-label="Betyg för Alva L."><option value="">–</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>F</option></select></div>
                <div class="t-row" data-name="Noah K."><span class="t-av">NK</span><span class="t-name">Noah K.</span><span class="t-p"><span class="t-prog"><i data-w="80%"></i></span><span class="t-num">4/5</span></span><span class="t-act"></span><select class="t-grade" aria-label="Betyg för Noah K."><option value="">–</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>F</option></select></div>
                <div class="t-row help" data-name="Elsa M."><span class="t-av">EM</span><span class="t-name">Elsa M.<small class="flag">Behöver hjälp</small></span><span class="t-p"><span class="t-prog"><i data-w="40%"></i></span><span class="t-num">2/5</span></span><span class="t-act"><button type="button" class="push" aria-label="Skicka påminnelse till Elsa M."><span class="icon" aria-hidden="true">notifications</span></button></span><select class="t-grade" aria-label="Betyg för Elsa M."><option value="">–</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>F</option></select></div>
                <div class="t-row" data-name="Liam S."><span class="t-av">LS</span><span class="t-name">Liam S.</span><span class="t-p"><span class="t-prog"><i data-w="100%"></i></span><span class="t-ok">5/5</span></span><span class="t-act"></span><select class="t-grade" aria-label="Betyg för Liam S."><option value="">–</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>F</option></select></div>
                <div class="t-row help" data-name="Maja H."><span class="t-av">MH</span><span class="t-name">Maja H.<small class="flag">Behöver hjälp</small></span><span class="t-p"><span class="t-prog"><i data-w="20%"></i></span><span class="t-num">1/5</span></span><span class="t-act"><button type="button" class="push" aria-label="Skicka påminnelse till Maja H."><span class="icon" aria-hidden="true">notifications</span></button></span><select class="t-grade" aria-label="Betyg för Maja H."><option value="">–</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>F</option></select></div>
              </div>
              <p class="t-foot" data-tfoot><span class="icon" aria-hidden="true">insights</span><span>Quizen är redan rättade · <b data-graded>0 av 5</b> betygsatta</span></p>
             </div>
             <div class="view" data-tview="lesson" hidden>
              <article class="ls-card">
                <div class="ls-img"><img src="filer/forsta-steget-omslag-800.jpg" alt="Illustration: tre trappsteg upp mot en flagga, med mynt och en bock" width="800" height="450" loading="lazy" decoding="async"></div>
                <div class="ls-body">
                  <small>Lektion 1 · Lektionspaket Ek 2b</small>
                  <h3>Första steg till att ta smarta ekonomiska beslut</h3>
                  <p>Behov eller önskemål, en enkel budget och pausregeln före köp.</p>
                  <div class="ls-meta"><span><span class="icon" aria-hidden="true">slideshow</span>8 bilder</span><span><span class="icon" aria-hidden="true">assignment</span>Arbetsblad</span><span><span class="icon" aria-hidden="true">quiz</span>Quiz med facit</span></div>
                </div>
              </article>
              <div class="ls-files">
                <a class="ls-file" href="../../larare-konto.html" data-file="presentationen"><span class="tool-fill" aria-hidden="true"></span><span class="ls-ic ppt" aria-hidden="true">P</span><span class="ls-txt"><b>Presentation</b><small>PowerPoint · .pptx</small></span><span class="icon ls-dl" aria-hidden="true">download</span></a>
                <a class="ls-file" href="../../larare-konto.html" data-file="lärarhandledningen"><span class="tool-fill" aria-hidden="true"></span><span class="ls-ic doc" aria-hidden="true">W</span><span class="ls-txt"><b>Lärarhandledning</b><small>Word · .docx</small></span><span class="icon ls-dl" aria-hidden="true">download</span></a>
              </div>
                <a class="ls-main" href="../../larare-konto.html" data-file="lektionen"><span class="tool-fill" aria-hidden="true"></span><span class="icon ls-dl" aria-hidden="true">download</span><span>Ladda ner lektionen</span><small>PowerPoint, lärarhandledning och arbetsblad</small></a>
             </div>
             </div>
              <div class="toast" role="status" aria-live="polite"><span class="icon" aria-hidden="true">check_circle</span><span data-toast></span></div>
            </div>
          </div>
          <button type="button" class="demo-next" data-tnext aria-label="Visa färdig lektion att ladda ner"><span class="icon" aria-hidden="true">arrow_forward</span><span class="demo-next-lbl">Färdig lektion</span></button>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 3. Vilka står bakom oss: bara kort, inga bilder -->
  <section class="section" id="partners" aria-labelledby="part-title">
    <div class="wrap">
      <div class="sec-head">
        <p class="eyebrow" data-reveal><span class="dot"></span>Vilka står bakom</p>
        <h2 class="h2 split" id="part-title">Byggt tillsammans med skolor och partners</h2>
        <p class="lead" data-reveal>UngEkonom är oberoende. Samarbeten påverkar aldrig innehållet.</p>
      </div>
      <div class="part-group">
        <h3 class="part-sub" data-reveal>Pilotskola</h3>
        <article class="card pilot" data-reveal>
          <div class="pilot-main">
            <span class="card-role"><span class="icon" aria-hidden="true">school</span>Pilotskola</span>
            <h3 class="card-org"><img src="../../stitch-assets/partners/affarsgymnasiet.png?v=2" alt="" width="40" height="40" loading="lazy" decoding="async"/>Affärsgymnasiet</h3>
            <p>Vår första gymnasieskola testar lektionspaketet med sina elever.</p>
            <a class="card-cta" href="../../for-gymnasieskolor.html">Bli nästa<span class="icon" aria-hidden="true">arrow_forward</span></a>
          </div>
          <div class="facts pilot-facts">
            <div class="fact"><b data-count="13">13</b><span>aktiva elever</span></div>
            <div class="fact"><b data-count="2">2</b><span>projekt i pilot</span></div>
            <div class="fact"><b data-count="6">6</b><span>personer i teamet</span></div>
          </div>
        </article>
      </div>
      <div class="part-group">
        <h3 class="part-sub" data-reveal>Rådgivargrupp</h3>
        <div class="cards advisors" data-stagger>
          <a class="card advisor-c" href="../../samarbete.html#radgivargrupp"><img class="advisor-img" src="../../stitch-assets/radgivare/oliver-lindh.jpg" alt="Oliver Lindh, privatrådgivare på Swedbank" width="900" height="891" loading="lazy" decoding="async"/><span class="card-role"><span class="icon" aria-hidden="true">psychology</span>Rådgivare</span><h3>Oliver Lindh</h3><p>Bollplank och rådgivare när vi spånar idéer, både praktiska och strategiska.</p><span class="card-cta">Läs mer<span class="icon" aria-hidden="true">arrow_forward</span></span></a>
          <article class="card advisor-c advisor-soon"><span class="advisor-ph" aria-hidden="true"><span class="icon">person</span></span><span class="card-role"><span class="icon" aria-hidden="true">psychology</span>Rådgivare</span><h3>Presenteras snart</h3><p>Fler i vår rådgivargrupp presenteras här när de är redo.</p></article>
          <article class="card advisor-c advisor-soon"><span class="advisor-ph" aria-hidden="true"><span class="icon">person</span></span><span class="card-role"><span class="icon" aria-hidden="true">psychology</span>Rådgivare</span><h3>Presenteras snart</h3><p>Fler i vår rådgivargrupp presenteras här när de är redo.</p></article>
        </div>
        <a class="card join join-wide" href="../../engagera-dig.html" data-reveal><span class="arrow"><span class="icon" aria-hidden="true">arrow_forward</span></span><h3>Vill du stå bakom UngEkonom?</h3><p>Engagera dig och hjälp fler gymnasieelever att lära sig om privatekonomi.</p></a>
      </div>
      </div>
    </div>
  </section>

  <!-- 4. CTA -->
  <section class="wrap" aria-labelledby="cta-title">
    <div class="cta" data-reveal>
      <canvas aria-hidden="true"></canvas>
      <p class="eyebrow"><span class="dot"></span>Kom igång</p>
      <h2 class="h2 split" id="cta-title">Din första lektion tar fem minuter</h2>
      <p class="lead">Skapa ett gratis konto och börja direkt. Lärare får ett färdigt lektionspaket till klassen.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="../../auth.html?mode=register"><span class="icon" aria-hidden="true">school</span>Skapa konto som elev<span class="icon" aria-hidden="true">arrow_forward</span></a>
        <a class="btn btn-ghost" href="mailto:hej@ungekonom.se?subject=Demo%20av%20UngEkonom%20f%C3%B6r%20l%C3%A4rare&amp;body=Hej!%20Jag%20vill%20g%C3%A4rna%20se%20en%20demo%20av%20UngEkonom.%0A%0ANamn%3A%20%0ASkola%3A%20%0AKlass%20och%20%C3%A4mne%3A%20"><span class="icon" aria-hidden="true">co_present</span>Begär demo för lärare</a>
      </div>
    </div>
  </section>
</main>

<!-- 5. Sidfot -->
<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="#top">{brand(t)}<span>UngEkonom</span></a>
        <p>Gratis lektioner i privatekonomi för dig som är 16–25 år. Utbildning, inte finansiell rådgivning.</p>
        <form class="news" id="nyhetsbrev" aria-label="Nyhetsbrev">
          <label class="sr" for="news-email">E-postadress</label>
          <input id="news-email" type="email" placeholder="Din e-post" autocomplete="email" required/>
          <button class="btn btn-primary" type="submit">Prenumerera</button>
        </form>
      </div>
      <nav aria-label="Lektioner"><h4>Lektioner</h4><ul>
        <li><a href="../../kurser.html">Alla kurser</a></li>
        <li><a href="../../kurser.html">Budget</a></li>
        <li><a href="../../kurser.html">Sparande</a></li>
        <li><a href="../../kurser.html">Aktier och fonder</a></li>
        <li><a href="../../for-larare.html">Lektionspaket för lärare</a></li>
      </ul></nav>
      <nav aria-label="Nyheter"><h4>Nyheter</h4><ul>
        <li><a href="../../index.html#artiklar">Artiklar</a></li>
        <li><a href="#nyhetsbrev">Nyhetsbrev</a></li>
        <li><a href="#" aria-disabled="true">Press <span class="soon">Snart</span></a></li>
      </ul></nav>
      <nav aria-label="Sociala medier"><h4>Sociala medier</h4><ul>
        <li><a href="#" aria-disabled="true"><span class="icon" aria-hidden="true">photo_camera</span>Instagram</a></li>
        <li><a href="#" aria-disabled="true"><span class="icon" aria-hidden="true">music_note</span>TikTok</a></li>
        <li><a href="https://www.linkedin.com/company/ungekonom/" target="_blank" rel="noopener"><span class="icon" aria-hidden="true">work</span>LinkedIn</a></li>
        <li><a href="#" aria-disabled="true"><span class="icon" aria-hidden="true">smart_display</span>YouTube</a></li>
      </ul></nav>
      <nav aria-label="Om UngEkonom"><h4>Om oss</h4><ul>
        <li><a href="../../var-vision.html">Vår vision</a></li>
        <li><a href="../../samarbete.html">Samarbete</a></li>
        <li><a href="../../fragor-och-svar.html">Frågor och svar</a></li>
        <li><a href="../../kontakt.html">Kontakt</a></li>
      </ul></nav>
    </div>
    <div class="foot-bottom">
      <span>© 2026 UngEkonom · Byggd med ♥ i Sverige</span>
      <span><a href="../../integritetspolicy.html">Integritetspolicy</a> · <a href="mailto:hej@ungekonom.se">hej@ungekonom.se</a></span>
    </div>
    <p class="mega" aria-hidden="true">UngEkonom</p>
  </div>
</footer>
</body>
</html>
'''
LIVE_HEAD = """<script>
// Återställningslänkar som landar på sajtens rot skickas vidare till nytt-losenord.html
if (/type=recovery|error_code=otp_expired/.test(location.hash)) location.replace('nytt-losenord.html' + location.hash);
</script>
"""
def fix(html, live):
    html = html.replace('href="landing.css', 'href="../../stitch-assets/landing/landing.css').replace('src="landing.js', 'src="../../stitch-assets/landing/landing.js')
    html = html.replace('"filer/', '"../../stitch-assets/landing/filer/')
    if not live: return html
    html = html.replace('../../', '')
    html = html.replace('<link rel="icon" href="stitch-assets/logo.svg"/>', '<link rel="icon" href="stitch-assets/app-icon.svg" type="image/svg+xml"/>', 1)
    html = html.replace('<meta name="robots" content="noindex"/>\n', '')
    html = re.sub(r'<title>[^<]*</title>', '<title>UngEkonom – Ekonomi för livet</title>', html, count=1)
    html = html.replace('</head>', LIVE_HEAD + '</head>', 1)
    # Ankare som andra sidor länkar till (index.html#...)
    html = html.replace('<section class="section" id="caset"', '<span id="ranta-pa-ranta" class="alias" aria-hidden="true"></span>\n  <section class="section" id="caset"', 1)
    html = html.replace('<section class="section" id="plattformen"', '<span id="hur-det-fungerar" class="alias" aria-hidden="true"></span><span id="amnen" class="alias" aria-hidden="true"></span>\n  <section class="section" id="plattformen"', 1)
    html = html.replace('<nav aria-label="Nyheter">', '<nav aria-label="Nyheter" id="artiklar">', 1)
    html = html.replace('<li><a href="index.html#artiklar">Artiklar</a></li>', '<li><a href="#" aria-disabled="true">Artiklar <span class="soon">Snart</span></a></li>', 1)
    # Nyhetsbrevet sparar inget ännu (inte med i integritetspolicyn), så live-sidan visar bara att det kommer
    html = re.sub(r'<form class="news" id="nyhetsbrev".*?</form>', '<p class="news-soon" id="nyhetsbrev"><span class="icon" aria-hidden="true">mail</span>Nyhetsbrevet startar snart.</p>', html, count=1, flags=re.S)
    assert 'id="nyhetsbrev"' in html and 'class="alias"' in html and '../../' not in html
    return html
for t in T:
    open(f'{root}/utkast/landing/{t}.html','w',encoding='utf-8').write(fix(page(t), False))
open(f'{root}/index.html','w',encoding='utf-8').write(fix(page('ungekonom'), True))
print('ok')
