#!/usr/bin/env python3
"""Generate the SQL migration for the class package "Kom igång med privatekonomi".

Three student tracks (quiz lessons) that replace the SOS Barnbyar lessons
barnbyar-1..5. The fourth track, Aktier, is only a locked card in the app
(stitch-assets/app.js, PACKAGE_LOCKED) and has no lesson row.

Run: python3 _tools/klasspaket_lektioner.py > supabase/migrations/<date>_klasspaket_lektioner.sql
"""
import json

PACKAGE_ID = 'test-lektion'          # kept: classes.package_id points at it
PACKAGE_TITLE = 'Kom igång med privatekonomi'


def step(n, total, title, body):
    return {'label': f'Steg {n} av {total} – {title}', 'title': title, 'body': body}


def q(question, options, correct, feedback):
    return {'question': question, 'options': options, 'correct_index': correct, 'feedback': feedback}


LESSONS = [
    {
        'id': 'klass-vardagsekonomi',
        'order_index': 1,
        'title': 'Vardagsekonomi',
        'description': 'Lön och skatt, fasta och rörliga utgifter, en budget som håller och en buffert för det oväntade.',
        'estimated_minutes': 7,
        'xp_reward': 50,
        'steps': [
            ('Pengar in: brutto och netto', """
<p>När du får ett jobb pratar ni om <strong>bruttolön</strong>, alltså lönen innan skatt. Det som kommer in på kontot är <strong>nettolönen</strong>, det som är kvar när skatten är dragen.</p>
<p>Skatten betalar bland annat skola, vård och kollektivtrafik. Hur mycket som dras beror på hur mycket du tjänar och vilken kommun du bor i.</p>
<div class="modal-callout">Planera alltid med nettolönen. Det är bara den du kan använda.</div>
<details class="deep"><summary>Fördjupning: lönespecifikationen</summary><p>Varje gång du får lön ska du få en lönespecifikation. Där står bruttolön, skatt, eventuella tillägg (till exempel OB för kvällar och helger) och nettolön. Kolla den varje gång. Fel händer, och det är du som märker dem först.</p></details>
"""),
            ('Pengar ut: fasta och rörliga utgifter', """
<p><strong>Fasta utgifter</strong> är ungefär lika stora varje månad: hyra, mobilabonnemang, busskort, försäkring och streamingtjänster.</p>
<p><strong>Rörliga utgifter</strong> ändras från månad till månad: mat, kläder, nöjen, fika och take away.</p>
<div class="modal-example"><div class="modal-example-label">Räkneexempel</div><p>En energidryck för 25 kr fem dagar i veckan<br>= 125 kr i veckan<br>= ungefär <strong>6 500 kr per år</strong></p></div>
<p>Små köp märks knappt en och en, men de blir mycket tillsammans. Det är oftast de rörliga utgifterna som är lättast att dra ner på.</p>
"""),
            ('Gör en budget som håller', """
<p>En <strong>budget</strong> är en plan för pengarna. Skriv upp allt som kommer in och allt som går ut under en månad.</p>
<div class="modal-example"><div class="modal-example-label">Exempel: Elias, 17 år</div><p>In: studiebidrag 1 250 kr + extrajobb 2 000 kr = <strong>3 250 kr</strong><br>Mobil: 200 kr · Gym: 300 kr · Mat och fika: 1 200 kr · Kläder: 600 kr · Nöjen: 450 kr<br>Kvar: <strong>500 kr</strong>, som han sparar</p></div>
<div class="modal-callout">Inkomster minus utgifter ska bli noll eller mer. Blir det minus behöver du ändra något.</div>
<details class="deep"><summary>Fördjupning: budgetregeln 50/30/20</summary><p>En vanlig tumregel är ungefär 50 % till behov, 30 % till önskemål och 20 % till sparande. Det går inte alltid att följa exakt, och det är okej. Det viktiga är att du vet vart pengarna tar vägen.</p></details>
"""),
            ('Buffert: pengar för det oväntade', """
<p>Mobilen går sönder, cykeln blir stulen eller det kommer en räkning du glömt. En <strong>buffert</strong> är pengar du lägger undan för just sånt.</p>
<p>Ha bufferten på ett eget sparkonto, så att du inte råkar använda den till vardagen. Börja smått. Redan 100 kr i månaden blir 1 200 kr på ett år.</p>
<div class="modal-callout">Med en buffert behöver du inte låna när något oväntat händer.</div>
"""),
        ],
        'quiz': [
            q('Vad är nettolön?', ['Lönen innan skatt', 'Lönen efter skatt, det som kommer in på kontot', 'Lönen plus semesterersättning', 'Det du sparar varje månad'], 1,
              'Rätt – nettolönen är det du faktiskt har att planera med.'),
            q('Vilken av de här är en fast utgift?', ['Fika med kompisar', 'Nya kläder', 'Mobilabonnemanget', 'Biobiljetter'], 2,
              'Rätt – mobilabonnemanget kostar ungefär lika mycket varje månad.'),
            q('Du köper en energidryck för 25 kr fem dagar i veckan. Ungefär hur mycket blir det på ett år?', ['650 kr', '1 300 kr', '6 500 kr', '65 000 kr'], 2,
              'Rätt – 125 kr i veckan gånger 52 veckor blir ungefär 6 500 kr.'),
            q('Din budget går 300 kr back varje månad. Vad är ett bra första steg?', ['Låna 300 kr varje månad', 'Se över de rörliga utgifterna och dra ner där', 'Sluta skriva upp utgifterna', 'Strunta i det, det löser sig'], 1,
              'Rätt – de rörliga utgifterna är oftast lättast att ändra.'),
            q('Vad är en buffert?', ['Ett lån från banken', 'Pengar som är undanlagda för oväntade utgifter', 'En sorts aktie', 'Skatten på lönen'], 1,
              'Rätt – en buffert gör att du inte behöver låna när något händer.'),
        ],
    },
    {
        'id': 'klass-lan',
        'order_index': 2,
        'title': 'Lån och krediter',
        'description': 'Vad ett lån kostar, köp nu – betala sen, sms-lån och vad som händer om en räkning inte betalas.',
        'estimated_minutes': 7,
        'xp_reward': 50,
        'steps': [
            ('Ett lån kostar pengar', """
<p>När du lånar får du pengar nu som du betalar tillbaka senare. Det kostar: du betalar <strong>ränta</strong>, och ofta också avgifter.</p>
<p>Jämför därför alltid lån med den <strong>effektiva räntan</strong>. Den visar hela kostnaden, med ränta och avgifter, räknat per år.</p>
<div class="modal-callout">Ju högre effektiv ränta och ju längre tid, desto dyrare blir lånet.</div>
<details class="deep"><summary>Fördjupning: under 18 år</summary><p>Är du under 18 år får du inte ta lån eller handla på kredit på egen hand. Det kräver att din vårdnadshavare godkänner det.</p></details>
"""),
            ('Köp nu – betala sen', """
<p>I många nätbutiker kan du välja att betala med faktura eller dela upp betalningen. Det känns smidigt, men det är också en <strong>kredit</strong>: du handlar för pengar du inte har betalat än.</p>
<div class="modal-example"><div class="modal-example-label">Exempel: Saga, 19 år</div><p>Saga köper skor för 1 200 kr på faktura och glömmer att betala. Hon får en påminnelse med avgift. Hon betalar inte då heller, och skulden går till inkasso med fler avgifter.<br>Skorna kostar till slut <strong>betydligt mer än 1 200 kr</strong>.</p></div>
<div class="modal-callout">Fråga dig själv: skulle jag köpa det här om jag var tvungen att betala i dag?</div>
"""),
            ('Sms-lån och snabblån', """
<p><strong>Sms-lån</strong> och andra snabblån är små lån som du får snabbt, ofta utan att någon frågar så mycket. De har ofta mycket hög effektiv ränta.</p>
<p>Lagen sätter vissa gränser. Räntan på sådana lån får inte vara hur hög som helst, och du ska aldrig behöva betala mer i ränta och avgifter än vad du lånade. Men det kan ändå bli dyrt.</p>
<div class="modal-callout">Ångrar du ett lån har du 14 dagars ångerrätt. Du betalar då tillbaka pengarna och räntan för dagarna du haft dem.</div>
"""),
            ('När räkningen inte blir betald', """
<p>En obetald räkning blir först en <strong>påminnelse</strong> och sedan ett <strong>inkassokrav</strong>. Betalar du inte då kan skulden hamna hos <strong>Kronofogden</strong>.</p>
<p>Då kan du få en <strong>betalningsanmärkning</strong>. Den syns i flera år och kan göra det svårt att hyra lägenhet, teckna mobilabonnemang eller få lån.</p>
<div class="modal-callout">Har du problem att betala? Kontakta företaget direkt och be om en betalningsplan. Kommunens budget- och skuldrådgivning hjälper dig gratis.</div>
"""),
        ],
        'quiz': [
            q('Vad är ränta?', ['En avgift för att spara', 'Priset för att låna pengar', 'En sorts skatt', 'Pengar från staten'], 1,
              'Rätt – räntan är vad det kostar att låna.'),
            q('Varför ska du jämföra lån med den effektiva räntan?', ['Den är alltid lägst', 'Den visar hela kostnaden, med avgifter', 'Den visar hur mycket du får låna', 'Den visar hur snabbt du får pengarna'], 1,
              'Rätt – med avgifterna inräknade ser du vad lånet faktiskt kostar.'),
            q('Du handlar på faktura. Vad har du gjort?', ['Betalat direkt', 'Handlat på kredit, du betalar senare', 'Sparat pengar', 'Fått rabatt'], 1,
              'Rätt – en faktura är en kredit. Pengarna måste betalas senare.'),
            q('Hur lång ångerrätt har du på ett lån?', ['Ingen alls', '24 timmar', '14 dagar', 'Ett år'], 2,
              'Rätt – du har 14 dagar på dig att ångra ett lån.'),
            q('Vad kan hända om en obetald skuld hamnar hos Kronofogden?', ['Ingenting', 'Du kan få en betalningsanmärkning', 'Skulden försvinner', 'Räntan blir lägre'], 1,
              'Rätt – en betalningsanmärkning kan göra det svårt att till exempel hyra lägenhet.'),
        ],
    },
    {
        'id': 'klass-fonder',
        'order_index': 3,
        'title': 'Fonder och sparande',
        'description': 'Vad en fond är, ränta på ränta, varför avgiften spelar roll och hur risk och tid hänger ihop.',
        'estimated_minutes': 7,
        'xp_reward': 50,
        'steps': [
            ('Vad är en fond?', """
<p>En <strong>fond</strong> är en korg med många aktier eller andra värdepapper. När du köper en del av fonden äger du alltså en liten bit av allt som finns i korgen.</p>
<p>En <strong>aktiefond</strong> äger aktier i många företag. En <strong>räntefond</strong> lånar ut pengar till till exempel staten och företag. En <strong>indexfond</strong> följer ett helt index, till exempel de största bolagen på en börs, och har oftast låg avgift.</p>
<div class="modal-callout">Fonder sprider risken. Går det dåligt för ett bolag påverkar det bara en liten del av fonden.</div>
"""),
            ('Ränta på ränta', """
<p>När dina pengar växer, växer också tillväxten. Det kallas <strong>ränta på ränta</strong>, och ju längre tid pengarna får växa, desto större blir effekten.</p>
<div class="modal-example"><div class="modal-example-label">Räkneexempel</div><p>Du sparar 500 kr i månaden i 20 år. Du har då satt in 120 000 kr.<br>Om värdet växer med 7 % i snitt per år kan det bli ungefär <strong>260 000 kr</strong>.</p></div>
<p>7 % är bara ett exempel. Ingen vet hur det går i framtiden, och vissa år går det ner.</p>
"""),
            ('Avgiften spelar roll', """
<p>Varje fond tar en avgift varje år, en procentsats av det du har i fonden. Den ser liten ut, men den dras varje år under hela tiden.</p>
<div class="modal-example"><div class="modal-example-label">Samma sparande, olika avgift</div><p>500 kr i månaden i 20 år, 7 % per år innan avgift:<br>Avgift 0,2 %: ungefär <strong>254 000 kr</strong><br>Avgift 1,5 %: ungefär <strong>218 000 kr</strong></p></div>
<div class="modal-callout">Skillnaden blir ungefär 36 000 kr, bara på grund av avgiften.</div>
"""),
            ('Risk och tid', """
<p>Ju mer en fond kan svänga, desto högre <strong>risk</strong>. Varje fond har en riskklass från 1 (låg) till 7 (hög). Aktiefonder svänger mer än räntefonder, men har historiskt växt mer på lång sikt.</p>
<p>Pengar du behöver snart, som bufferten, passar bättre på ett sparkonto. Pengar som kan stå orörda i många år passar bättre i fonder.</p>
<div class="modal-callout">Historisk avkastning är ingen garanti. Sprid riskerna och spara långsiktigt.</div>
<details class="deep"><summary>Fördjupning: ISK och premiepension</summary><p>Många sparar i fonder på ett <strong>investeringssparkonto (ISK)</strong>. Där betalar du en låg schablonskatt i stället för skatt på vinsten när du säljer. Är du under 18 år behöver en vårdnadshavare hjälpa till att öppna det.</p><p>Alla som jobbar i Sverige sparar också till pensionen. En del av den, premiepensionen, placeras i fonder som du själv kan välja.</p></details>
"""),
        ],
        'quiz': [
            q('Vad är en fond?', ['Ett lån från banken', 'En korg med många aktier eller andra värdepapper', 'Ett sparkonto med fast ränta', 'En enda aktie'], 1,
              'Rätt – i en fond äger du en liten bit av allt som finns i korgen.'),
            q('Varför är en fond ofta mindre riskabel än en enda aktie?', ['Den kan aldrig gå ner', 'Risken sprids på många bolag', 'Staten garanterar den', 'Den har ingen avgift'], 1,
              'Rätt – går det dåligt för ett bolag påverkar det bara en liten del av fonden.'),
            q('Vad betyder ränta på ränta?', ['Att du betalar dubbel ränta på lån', 'Att tillväxten också växer', 'Att räntan är fast', 'Att banken tar en avgift'], 1,
              'Rätt – och ju längre tid, desto större blir effekten.'),
            q('Två fonder växer lika mycket. Den ena har avgift 0,2 %, den andra 1,5 %. Vad händer på 20 år?', ['Ingen skillnad', 'Fonden med lägre avgift ger mer pengar', 'Fonden med högre avgift ger mer pengar', 'Avgiften dras bara första året'], 1,
              'Rätt – avgiften dras varje år, så en låg avgift lönar sig.'),
            q('Var passar din buffert bäst?', ['I en aktiefond med hög risk', 'På ett sparkonto', 'I en enda aktie', 'Som kontanter i plånboken'], 1,
              'Rätt – pengar du kan behöva snart ska inte svänga i värde.'),
        ],
    },
]


def sql_str(s):
    return "'" + s.replace("'", "''") + "'"


def main():
    out = [
        '-- Class package "Kom igång med privatekonomi" (package id stays test-lektion, which',
        '-- classes.package_id points at). Replaces the SOS Barnbyar lessons barnbyar-1..5 with',
        '-- three student tracks. The fourth track, Aktier, is a locked card in the app only.',
        '-- Generated by _tools/klasspaket_lektioner.py, edit there and regenerate.',
        f"update public.lesson_packages set title = {sql_str(PACKAGE_TITLE)} where id = {sql_str(PACKAGE_ID)};",
        "delete from public.lessons where id in ('barnbyar-1','barnbyar-2','barnbyar-3','barnbyar-4','barnbyar-5');",
    ]
    for l in LESSONS:
        n = len(l['steps'])
        content = {
            'steps': [step(i + 1, n, t, ' '.join(b.split())) for i, (t, b) in enumerate(l['steps'])],
            'quiz': l['quiz'],
        }
        cols = dict(id=l['id'], category='klasspaket', order_index=l['order_index'], title=l['title'],
                    description=l['description'], estimated_minutes=l['estimated_minutes'],
                    xp_reward=l['xp_reward'], package_id=PACKAGE_ID)
        vals = ', '.join(sql_str(v) if isinstance(v, str) else str(v) for v in cols.values())
        out.append(
            f"insert into public.lessons ({', '.join(cols)}, content) values ({vals}, "
            f"{sql_str(json.dumps(content, ensure_ascii=False))}::jsonb)\n"
            "  on conflict (id) do update set category = excluded.category, order_index = excluded.order_index, "
            "title = excluded.title, description = excluded.description, estimated_minutes = excluded.estimated_minutes, "
            "xp_reward = excluded.xp_reward, package_id = excluded.package_id, content = excluded.content;"
        )
    print('\n'.join(out))


if __name__ == '__main__':
    main()
