#!/usr/bin/env python3
"""Genera le pagine statiche del sito di Ohmnia Sim (GitHub Pages).

Uso:  python3 _build/build.py      (dalla cartella del sito)
Ogni testo è bilingue: t('italiano', 'english') produce due <span lang>,
il CSS mostra solo la lingua scelta (html[data-l]).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EMAIL = "antonino.maresca@hotmail.it"   # cambiare qui con l'email di supporto definitiva
OWNER = "Antonino Maresca"
UPDATED_IT, UPDATED_EN = "2 dicembre 2026", "2 December 2026"


def t(it, en, tag="span"):
    return f'<{tag} lang="it">{it}</{tag}><{tag} lang="en">{en}</{tag}>'


def b(it, en):          # blocco bilingue (div)
    return f'<div lang="it">{it}</div>\n<div lang="en">{en}</div>'


NAV = [
    ("index.html", "Prodotto", "Product", True),
    ("pricing.html", "Prezzi", "Pricing", False),
    ("support.html", "Supporto", "Support", True),
]

LANG_JS = """<script>
(function(){var k='ohmnia-site-lang',d=document.documentElement,l;
try{l=localStorage.getItem(k)}catch(e){}
if(!l){l=(navigator.language||'en').toLowerCase().indexOf('it')===0?'it':'en'}
d.setAttribute('data-l',l);d.lang=l;
window.setLang=function(x){d.setAttribute('data-l',x);d.lang=x;try{localStorage.setItem(k,x)}catch(e){}
document.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===x)});
var t=document.querySelector('meta[name="t-'+x+'"]');if(t)document.title=t.content;};
document.addEventListener('DOMContentLoaded',function(){setLang(d.getAttribute('data-l'))});})();
</script>"""


def page(fname, title_it, title_en, desc_en, body):
    nav = "".join(
        f'<a href="{h}"{" class=opt" if opt else ""}{" aria-current=page" if h == fname else ""}>{t(i, e)}</a>'
        for h, i, e, opt in NAV)
    html = f"""<!doctype html>
<html lang="en" data-l="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title_en}</title>
<meta name="t-it" content="{title_it}"><meta name="t-en" content="{title_en}">
<meta name="description" content="{desc_en}">
<meta name="theme-color" content="#07130d">
<meta property="og:title" content="{title_en}">
<meta property="og:description" content="{desc_en}">
<meta property="og:image" content="assets/img/bode.webp">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/site.css">
{LANG_JS}
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="index.html"><img src="assets/mark.svg" alt=""><span>Ohmnia <b>Sim</b></span></a>
  <nav class="nav">{nav}
    <div class="lang" role="group" aria-label="Language"><button data-l="it" onclick="setLang('it')">IT</button><button data-l="en" onclick="setLang('en')">EN</button></div>
  </nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <span>© 2026 {OWNER} · Ohmnia Sim</span>
  <nav>
    <a href="pricing.html">{t('Prezzi', 'Pricing')}</a>
    <a href="support.html">{t('Supporto', 'Support')}</a>
    <a href="privacy.html">Privacy</a>
    <a href="terms.html">{t('Termini', 'Terms')}</a>
    <a href="mailto:{EMAIL}">{t('Contatti', 'Contact')}</a>
  </nav>
</div></footer>
</body>
</html>
"""
    (ROOT / fname).write_text(html, encoding="utf-8")
    print("scritto", fname)


# ------------------------------------------------------------------ home
HOME = f"""
<div class="wrap hero">
  <span class="eyebrow">iPhone · iPad · Mac · Web</span>
  <h1>{t('Dal filtro RC all’<em>Arduino</em>.<br>Un solo simulatore.',
         'From RC filters to <em>Arduino</em>.<br>One simulator.')}</h1>
  <p class="lead">{t(
    'Ohmnia Sim unisce l’analisi SPICE, la funzione di trasferimento H(s) e la co-simulazione di firmware e circuito. Disegni lo schema, premi Simula e vedi Bode, poli e zeri, forme d’onda e il tuo sketch Arduino che muove motori e accende display.',
    'Ohmnia Sim brings SPICE analysis, the H(s) transfer function and firmware-plus-circuit co-simulation together. Draw the schematic, press Simulate, and see Bode plots, poles and zeros, waveforms and your Arduino sketch driving motors and displays.')}</p>
  <div class="cta">
    <a class="btn primary" href="mailto:{EMAIL}?subject=Ohmnia%20Sim%20launch">{t('Avvisami al lancio', 'Notify me at launch')}</a>
    <a class="btn" href="pricing.html">{t('Free e Pro', 'Free and Pro')} →</a>
  </div>
  <p class="note">{t('In arrivo sull’App Store per iPhone, iPad e Mac.', 'Coming soon to the App Store for iPhone, iPad and Mac.')}</p>
  <div class="shot"><img src="assets/img/bode.webp" width="1600" height="1000" alt="Ohmnia Sim: MFB band-pass filter with its Bode plot"></div>
</div>

<section class="band"><div class="wrap stats">
  <div><b>86</b><span>{t('circuiti di esempio pronti', 'ready-made example circuits')}</span></div>
  <div><b>{t('≤ 0,01 dB','≤ 0.01 dB')}</b><span>{t('scarto da ngspice sugli esempi AC', 'deviation from ngspice on AC examples')}</span></div>
  <div><b>22</b><span>{t('periferiche maker per Arduino', 'maker peripherals for Arduino')}</span></div>
  <div><b>6</b><span>{t('lingue: IT, EN, FR, DE, JA, ZH', 'languages: EN, IT, FR, DE, JA, ZH')}</span></div>
</div></section>

<section><div class="wrap">
  <h2>{t('Tutto quello che serve a chi progetta', 'Everything a designer needs')}</h2>
  <p class="sub">{t('Pensato da un ingegnere elettronico per chi studia, insegna e progetta: niente installazioni, niente account, i calcoli girano sul tuo dispositivo.',
                    'Built by an electronics engineer for people who study, teach and design: no installs, no account, and every calculation runs on your device.')}</p>
  <div class="grid">
    <div class="card"><span class="ico">H(s)</span><h3>{t('Funzione di trasferimento', 'Transfer function')}</h3>
      <p>{t('H(s) = Vout/Vin con poli e zeri, Bode, Nyquist, Nichols, Smith, risposta al gradino e all’impulso.', 'H(s) = Vout/Vin with poles and zeros, Bode, Nyquist, Nichols, Smith, step and impulse response.')}</p></div>
    <div class="card"><span class="ico">.tran .dc .ac</span><h3>{t('Analisi come in SPICE', 'SPICE-style analyses')}</h3>
      <p>{t('Punto di lavoro, transitorio, DC annidata, rumore, .tf, .step, FRA. Modelli Gummel-Poon, VDMOS, JFET e sottocircuiti.', 'Operating point, transient, nested DC, noise, .tf, .step, FRA. Gummel-Poon, VDMOS and JFET models plus subcircuits.')}</p></div>
    <div class="card"><span class="ico">ATmega328P</span><h3>{t('Arduino ciclo per ciclo', 'Cycle-accurate Arduino')}</h3>
      <p>{t('Carichi il .hex del tuo sketch e il microcontrollore gira insieme al circuito analogico: PWM, ADC, UART, I2C, SPI, interrupt.', 'Load your sketch’s .hex and the microcontroller runs together with the analog circuit: PWM, ADC, UART, I2C, SPI, interrupts.')}</p></div>
    <div class="card"><span class="ico">⚙ ↻</span><h3>{t('Motori e periferiche', 'Motors and peripherals')}</h3>
      <p>{t('Motori DC, BLDC e passo-passo, servo, driver A4988, LCD, OLED, NeoPixel, sensori: animati e interattivi durante la simulazione.', 'DC, BLDC and stepper motors, servos, A4988 drivers, LCDs, OLEDs, NeoPixels, sensors: animated and interactive while simulating.')}</p></div>
    <div class="card"><span class="ico">∿ ⎍</span><h3>{t('Strumenti virtuali', 'Virtual instruments')}</h3>
      <p>{t('Oscilloscopio a 4 canali, analizzatore logico a 8 canali e terminale seriale in finestre mobili.', '4-channel oscilloscope, 8-channel logic analyzer and serial terminal in floating windows.')}</p></div>
    <div class="card"><span class="ico">.asc .lib</span><h3>{t('Compatibile con i tuoi file', 'Works with your files')}</h3>
      <p>{t('Importa schemi LTspice .asc e librerie .model/.subckt, esporta la netlist SPICE.', 'Import LTspice .asc schematics and .model/.subckt libraries, export the SPICE netlist.')}</p></div>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>{t('Il firmware vede il circuito vero', 'Your firmware sees a real circuit')}</h2>
    <p class="sub" style="margin-bottom:0">{t('Gli esempi «Arduino per maker» usano sketch veri compilati come nell’IDE, con le librerie originali.', 'The “Arduino for makers” examples use real sketches compiled as in the IDE, with the original libraries.')}</p>
    <ul class="ticks">
      <li>{t('<b>Stazione meteo</b>: DHT22 e OLED SSD1306', '<b>Weather station</b>: DHT22 and SSD1306 OLED')}</li>
      <li>{t('<b>Sensore di parcheggio</b>: HC-SR04, LCD I2C e cicalino', '<b>Parking sensor</b>: HC-SR04, I2C LCD and buzzer')}</li>
      <li>{t('<b>Serratura a codice</b>: tastierino 4×4 e relè', '<b>Code lock</b>: 4×4 keypad and relay')}</li>
      <li>{t('<b>NEMA 17 con A4988</b> a ¼ di passo', '<b>NEMA 17 with A4988</b> at ¼ step')}</li>
    </ul>
  </div>
  <div class="shot"><img src="assets/img/arduino.webp" width="1200" height="481" loading="lazy" alt="Arduino weather station simulated in Ohmnia Sim"></div>
</div></section>

<section><div class="wrap split rev">
  <div>
    <h2>{t('Tocca, trascina, ascolta', 'Touch, drag, listen')}</h2>
    <p class="sub" style="margin-bottom:0">{t('Durante la simulazione premi i pulsanti, giri il potenziometro, avvicini l’ostacolo al sensore a ultrasuoni e senti il cicalino. Funziona con mouse, dito e Apple Pencil.',
      'While it runs, press buttons, turn the potentiometer, move the obstacle in front of the ultrasonic sensor and hear the buzzer. Works with mouse, finger and Apple Pencil.')}</p>
  </div>
  <div class="shot"><img src="assets/img/parking.webp" width="1200" height="521" loading="lazy" alt="Parking sensor with HC-SR04 and LCD in Ohmnia Sim"></div>
</div></section>

<section class="band"><div class="wrap" style="text-align:center">
  <h2>{t('Inizia gratis, passa a Pro quando ti serve', 'Start free, go Pro when you need it')}</h2>
  <p class="sub" style="margin:0 auto 26px">{t('La versione Free copre l’analisi dei circuiti analogici. Pro aggiunge microcontrollori, periferiche e strumenti.', 'The Free version covers analog circuit analysis. Pro adds microcontrollers, peripherals and instruments.')}</p>
  <a class="btn primary" href="pricing.html">{t('Confronta i piani', 'Compare plans')} →</a>
</div></section>
"""

# ------------------------------------------------------------------ pricing
Y, N = '<span class="y">✓</span>', '—'
ROWS = [
    ("Editor di schemi, 6 lingue", "Schematic editor, 6 languages", Y, Y),
    ("H(s), poli e zeri, Bode, Nyquist, Nichols, Smith", "H(s), poles and zeros, Bode, Nyquist, Nichols, Smith", Y, Y),
    ("Punto di lavoro, .ac, .dc, .tran", "Operating point, .ac, .dc, .tran", Y, Y),
    ("64 esempi di circuiti analogici", "64 analog example circuits", Y, Y),
    ("Import .asc e librerie SPICE, export netlist", ".asc and SPICE library import, netlist export", Y, Y),
    (".noise, .step, .four, FRA", ".noise, .step, .four, FRA", N, Y),
    ("ATmega328P (Arduino Uno) con firmware .hex", "ATmega328P (Arduino Uno) running .hex firmware", N, Y),
    ("22 periferiche maker, motori e display", "22 maker peripherals, motors and displays", N, Y),
    ("Oscilloscopio, analizzatore logico, terminale", "Oscilloscope, logic analyzer, terminal", N, Y),
    ("22 esempi Arduino e microcontrollori", "22 Arduino and microcontroller examples", N, Y),
    ("Nuove funzioni Pro con gli aggiornamenti", "New Pro features with every update", N, Y),
]
rows = "".join(f"<tr><th scope=row style='font-weight:500'>{t(i, e)}</th><td>{f}</td><td>{p}</td></tr>" for i, e, f, p in ROWS)

PRICING = f"""
<div class="wrap hero" style="padding-bottom:10px">
  <h1>{t('Prezzi semplici', 'Simple pricing')}</h1>
  <p class="lead">{t('Scarichi gratis, provi il Pro senza impegno, e un solo acquisto vale su iPhone, iPad e Mac.', 'Download for free, try Pro with no commitment, and one purchase works on iPhone, iPad and Mac.')}</p>
</div>
<section style="padding-top:20px"><div class="wrap">
  <div class="plans">
    <div class="card plan">
      <h3>Free</h3>
      <div class="price">0 €</div>
      <p>{t('Per studiare e analizzare circuiti analogici.', 'For learning and analysing analog circuits.')}</p>
      <ul class="ticks">
        <li>{t('Funzione di trasferimento e diagrammi', 'Transfer function and plots')}</li>
        <li>{t('Analisi .ac, .dc, .tran', '.ac, .dc, .tran analyses')}</li>
        <li>{t('64 esempi analogici', '64 analog examples')}</li>
        <li>{t('Nessun account, nessuna pubblicità', 'No account, no ads')}</li>
      </ul>
      <a class="btn" href="index.html">{t('Scopri il prodotto', 'See the product')}</a>
    </div>
    <div class="card plan pro">
      <h3>Pro <span class="badge">{t('Prova gratuita', 'Free trial')}</span></h3>
      <div class="price">{t('Prezzo al lancio', 'Price at launch')}</div>
      <p>{t('Mensile, annuale o acquisto unico a vita.', 'Monthly, yearly or a one-time lifetime purchase.')}</p>
      <ul class="ticks">
        <li>{t('Tutto il piano Free', 'Everything in Free')}</li>
        <li>{t('Arduino (ATmega328P) con il tuo firmware', 'Arduino (ATmega328P) running your firmware')}</li>
        <li>{t('Motori, display, sensori e strumenti', 'Motors, displays, sensors and instruments')}</li>
        <li>{t('Un acquisto per iPhone, iPad e Mac', 'One purchase for iPhone, iPad and Mac')}</li>
      </ul>
      <a class="btn primary" href="mailto:{EMAIL}?subject=Ohmnia%20Sim%20Pro">{t('Avvisami al lancio', 'Notify me at launch')}</a>
    </div>
    <div class="card plan">
      <h3>{t('Scuole e università', 'Schools and universities')}</h3>
      <div class="price">{t('Su richiesta', 'On request')}</div>
      <p>{t('Licenze Pro per classi e laboratori.', 'Pro licences for classes and labs.')}</p>
      <ul class="ticks">
        <li>{t('Tutte le funzioni Pro', 'All Pro features')}</li>
        <li>{t('Licenze per classe o per istituto', 'Per-class or campus licences')}</li>
        <li>{t('Esempi e materiale didattico', 'Examples and teaching material')}</li>
      </ul>
      <a class="btn" href="mailto:{EMAIL}?subject=Ohmnia%20Sim%20Education">{t('Scrivici', 'Contact us')}</a>
    </div>
  </div>

  <table class="cmp">
    <thead><tr><th></th><th>Free</th><th>Pro</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>

  <p class="note">{t(
    'Su App Store gli acquisti e gli abbonamenti sono gestiti da Apple e si possono annullare in qualsiasi momento dalle Impostazioni del dispositivo. I prezzi includono l’IVA dove applicabile.',
    'On the App Store, purchases and subscriptions are handled by Apple and can be cancelled at any time in your device Settings. Prices include VAT where applicable.')}</p>
</div></section>
"""

# ------------------------------------------------------------------ support
SUPPORT = f"""
<div class="wrap prose">
  <h1>{t('Supporto', 'Support')}</h1>
  <p class="upd">{t('Ti rispondiamo di solito entro 2 giorni lavorativi.', 'We usually reply within 2 business days.')}</p>
  <div class="card" style="margin-bottom:28px">
    <h3>{t('Scrivici', 'Write to us')}</h3>
    <p>{t('Email:', 'Email:')} <a href="mailto:{EMAIL}?subject=Ohmnia%20Sim%20support">{EMAIL}</a></p>
    <p style="margin-top:8px">{t('Indica il dispositivo, la versione dell’app (la trovi nella guida, tasto ?) e, se puoi, allega lo schema salvato (.json) o un’immagine del problema.',
      'Please include your device, the app version (shown in the guide, ? button) and, if possible, attach the saved schematic (.json) or a screenshot.')}</p>
  </div>

  <h2>{t('Domande frequenti', 'Frequently asked questions')}</h2>
  {b('''
  <details><summary>Serve una connessione a internet?</summary><p>No. Ohmnia Sim fa tutti i calcoli sul tuo dispositivo e funziona anche offline.</p></details>
  <details><summary>Dove vengono salvati i miei schemi?</summary><p>Sul tuo dispositivo, o nei file che scegli tu (per esempio in iCloud Drive). Non abbiamo server che ricevono i tuoi progetti.</p></details>
  <details><summary>Ho comprato Pro su iPhone: vale anche su iPad e Mac?</summary><p>Sì. Usa lo stesso Account Apple e tocca «Ripristina acquisti» nella schermata Pro.</p></details>
  <details><summary>Come annullo l’abbonamento?</summary><p>Da Impostazioni › [il tuo nome] › Abbonamenti su iPhone e iPad, o da App Store › il tuo profilo › Abbonamenti su Mac. Pro resta attivo fino alla fine del periodo già pagato.</p></details>
  <details><summary>Come chiedo un rimborso?</summary><p>Gli acquisti su App Store sono rimborsati da Apple: vai su reportaproblem.apple.com e scegli l’acquisto. Se hai problemi scrivici e ti aiutiamo.</p></details>
  <details><summary>Come carico il mio sketch Arduino?</summary><p>Compila lo sketch nell’Arduino IDE con «Esporta binario compilato», poi apri il file .hex dalle proprietà del microcontrollore nello schema.</p></details>
  <details><summary>I risultati coincidono con LTspice o ngspice?</summary><p>Sugli esempi di analisi AC lo scarto rispetto a ngspice è inferiore a 0,01 dB. I modelli delle periferiche maker sono comportamentali: verifica sempre i progetti reali con prove di laboratorio.</p></details>
  <details><summary>Avete licenze per scuole?</summary><p>Sì, scrivici indicando la scuola e il numero di studenti.</p></details>
  ''', '''
  <details><summary>Do I need an internet connection?</summary><p>No. Ohmnia Sim runs every calculation on your device and works offline.</p></details>
  <details><summary>Where are my schematics stored?</summary><p>On your device, or in the files you choose (for example in iCloud Drive). We have no servers that receive your projects.</p></details>
  <details><summary>I bought Pro on iPhone: does it work on iPad and Mac too?</summary><p>Yes. Use the same Apple Account and tap “Restore purchases” on the Pro screen.</p></details>
  <details><summary>How do I cancel my subscription?</summary><p>On iPhone and iPad go to Settings › [your name] › Subscriptions; on Mac, App Store › your profile › Subscriptions. Pro stays active until the end of the period you already paid for.</p></details>
  <details><summary>How do I get a refund?</summary><p>App Store purchases are refunded by Apple: go to reportaproblem.apple.com and select the purchase. If you run into trouble, write to us and we will help.</p></details>
  <details><summary>How do I load my Arduino sketch?</summary><p>Compile the sketch in the Arduino IDE with “Export compiled binary”, then open the .hex file from the microcontroller’s properties in the schematic.</p></details>
  <details><summary>Do results match LTspice or ngspice?</summary><p>On the AC analysis examples the deviation from ngspice is below 0.01 dB. Maker peripheral models are behavioural: always verify real designs on the bench.</p></details>
  <details><summary>Do you offer school licences?</summary><p>Yes, write to us with your school and the number of students.</p></details>
  ''')}
</div>
"""

# ------------------------------------------------------------------ privacy
PRIVACY = f"""
<div class="wrap prose">
  <h1>{t('Informativa sulla privacy', 'Privacy Policy')}</h1>
  <p class="upd">{t('Ultimo aggiornamento: ' + UPDATED_IT, 'Last updated: ' + UPDATED_EN)}</p>
  {b(f'''
  <p><b>In breve: Ohmnia Sim non raccoglie dati personali.</b> Non richiede un account, non contiene pubblicità né strumenti di analisi o tracciamento, e i tuoi schemi restano sul tuo dispositivo.</p>
  <h2>Titolare del trattamento</h2>
  <p>{OWNER}, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <h2>L’app Ohmnia Sim</h2>
  <ul>
    <li><b>Schemi e impostazioni</b> (lingua, disposizione delle finestre) sono salvati solo sul tuo dispositivo o nei file che scegli tu, per esempio in iCloud Drive, che è gestito da Apple secondo la sua informativa. Noi non vi abbiamo accesso.</li>
    <li><b>Firmware .hex</b> che carichi viene eseguito localmente e salvato dentro lo schema; non viene inviato a nessuno.</li>
    <li><b>Acquisti</b>: sull’App Store pagamenti e abbonamenti sono gestiti da Apple. Riceviamo da Apple solo dati aggregati e anonimi sulle vendite, mai il tuo nome o i tuoi dati di pagamento. L’app verifica sul dispositivo, tramite StoreKit, se hai diritto alle funzioni Pro.</li>
    <li><b>Dati diagnostici</b>: se hai scelto di condividerli con gli sviluppatori nelle impostazioni del dispositivo, Apple può fornirci rapporti di arresto anomalo anonimi. Li usiamo solo per correggere errori.</li>
  </ul>
  <h2>Questo sito</h2>
  <p>Il sito è ospitato da GitHub Pages (GitHub, Inc.). Come ogni server web, GitHub registra l’indirizzo IP dei visitatori per sicurezza e funzionamento del servizio; vedi l’informativa di GitHub. Il sito non usa cookie, né strumenti di analisi, né font o script di terze parti. La lingua scelta è salvata solo nel tuo browser.</p>
  <h2>Email</h2>
  <p>Se ci scrivi, usiamo il tuo indirizzo e il contenuto del messaggio solo per risponderti, e li conserviamo per il tempo necessario a gestire la richiesta. La base giuridica è la tua richiesta (art. 6.1.b GDPR).</p>
  <h2>Minori</h2>
  <p>L’app non raccoglie dati personali di nessuno, compresi i minori, e può essere usata a scuola.</p>
  <h2>I tuoi diritti</h2>
  <p>Hai diritto di accesso, rettifica, cancellazione, limitazione, portabilità e opposizione (artt. 15–22 GDPR): scrivici all’indirizzo sopra. Puoi anche presentare reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>
  <h2>Modifiche</h2>
  <p>Se questa informativa cambia, pubblicheremo qui la nuova versione con la data di aggiornamento.</p>
  ''', f'''
  <p><b>In short: Ohmnia Sim does not collect personal data.</b> It needs no account, has no ads, analytics or tracking, and your schematics stay on your device.</p>
  <h2>Data controller</h2>
  <p>{OWNER}, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <h2>The Ohmnia Sim app</h2>
  <ul>
    <li><b>Schematics and settings</b> (language, window layout) are stored only on your device or in files you choose, for example in iCloud Drive, which Apple operates under its own privacy policy. We have no access to them.</li>
    <li><b>.hex firmware</b> you load runs locally and is saved inside the schematic; it is never sent anywhere.</li>
    <li><b>Purchases</b>: on the App Store, payments and subscriptions are handled by Apple. Apple gives us only aggregated, anonymous sales data, never your name or payment details. The app checks on the device, through StoreKit, whether you are entitled to Pro features.</li>
    <li><b>Diagnostics</b>: if you chose to share them with app developers in your device settings, Apple may give us anonymous crash reports. We use them only to fix bugs.</li>
  </ul>
  <h2>This website</h2>
  <p>This site is hosted on GitHub Pages (GitHub, Inc.). Like any web server, GitHub logs visitors’ IP addresses for security and to operate the service; see GitHub’s privacy statement. The site uses no cookies, no analytics and no third-party fonts or scripts. Your language choice is stored only in your browser.</p>
  <h2>Email</h2>
  <p>If you write to us, we use your address and message only to reply, and keep them only as long as needed to handle your request. The legal basis is your request (Art. 6(1)(b) GDPR).</p>
  <h2>Children</h2>
  <p>The app collects no personal data from anyone, including children, and can be used in schools.</p>
  <h2>Your rights</h2>
  <p>You have the right to access, rectify, erase, restrict, port and object to processing of your data (Arts. 15–22 GDPR): write to the address above. You can also lodge a complaint with your data protection authority (in Italy, the Garante per la protezione dei dati personali).</p>
  <h2>Changes</h2>
  <p>If this policy changes, we will publish the new version here with its date.</p>
  ''')}
</div>
"""

# ------------------------------------------------------------------ terms
TERMS = f"""
<div class="wrap prose">
  <h1>{t('Termini d’uso', 'Terms of Use')}</h1>
  <p class="upd">{t('Ultimo aggiornamento: ' + UPDATED_IT, 'Last updated: ' + UPDATED_EN)}</p>
  {b(f'''
  <p>Ohmnia Sim è un software di {OWNER} («noi»). Usando l’app accetti questi termini.</p>
  <h2>Licenza</h2>
  <p>Ti concediamo una licenza personale, non esclusiva e non trasferibile per usare Ohmnia Sim. Per le copie scaricate dall’App Store vale il Contratto di licenza standard per l’utente finale di Apple (EULA), integrato da questi termini; in caso di conflitto prevale l’EULA di Apple. Non puoi copiare, decompilare o rivendere il software, salvo quanto consentito dalla legge.</p>
  <h2>Ohmnia Sim Pro</h2>
  <ul>
    <li>Pro è disponibile come abbonamento mensile o annuale, o come acquisto unico a vita. I prezzi sono indicati nell’app prima dell’acquisto.</li>
    <li>Gli abbonamenti si rinnovano automaticamente alla fine di ogni periodo, salvo disdetta almeno 24 ore prima della scadenza dalle impostazioni del tuo Account Apple. La prova gratuita, se offerta, si converte in abbonamento a pagamento se non la annulli prima della fine.</li>
    <li>Pagamenti, rinnovi e rimborsi sono gestiti da Apple secondo le sue condizioni.</li>
    <li>Le funzioni incluse in Pro possono cambiare con gli aggiornamenti; non toglieremo funzioni a chi ha acquistato Pro a vita senza offrire un’alternativa equivalente.</li>
  </ul>
  <h2>Uso dei risultati</h2>
  <p>Ohmnia Sim è uno strumento di studio e di progettazione. I modelli sono approssimazioni: i risultati possono differire dal comportamento dei circuiti reali. Non usarli come unica verifica per apparecchi medicali, di sicurezza o ad alta tensione. Verifica sempre i progetti con prove reali.</p>
  <h2>I tuoi contenuti</h2>
  <p>Gli schemi e i firmware che crei o carichi restano tuoi. Sei responsabile di avere il diritto di usarli.</p>
  <h2>Garanzia e responsabilità</h2>
  <p>Il software è fornito «così com’è», nei limiti consentiti dalla legge. Non rispondiamo di danni indiretti derivanti dall’uso dei risultati delle simulazioni. Restano salvi i diritti inderogabili dei consumatori, compresa la garanzia legale di conformità prevista dal Codice del consumo.</p>
  <h2>Componenti di terzi</h2>
  <p>Ohmnia Sim include avr8js (licenza MIT, © Uri Shaked). Gli avvisi completi sono nella guida dell’app.</p>
  <h2>Legge applicabile</h2>
  <p>Questi termini sono regolati dalla legge italiana. Se sei un consumatore, mantieni la tutela delle norme inderogabili del tuo paese di residenza e puoi rivolgerti al giudice del luogo in cui risiedi.</p>
  <h2>Contatti</h2>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  ''', f'''
  <p>Ohmnia Sim is software by {OWNER} (“we”). By using the app you agree to these terms.</p>
  <h2>Licence</h2>
  <p>We grant you a personal, non-exclusive, non-transferable licence to use Ohmnia Sim. For copies downloaded from the App Store, Apple’s Standard Licensed Application End User License Agreement (EULA) applies, supplemented by these terms; if they conflict, Apple’s EULA prevails. You may not copy, decompile or resell the software except as permitted by law.</p>
  <h2>Ohmnia Sim Pro</h2>
  <ul>
    <li>Pro is available as a monthly or yearly subscription, or as a one-time lifetime purchase. Prices are shown in the app before you buy.</li>
    <li>Subscriptions renew automatically at the end of each period unless cancelled at least 24 hours before it ends, in your Apple Account settings. A free trial, if offered, converts to a paid subscription unless you cancel before it ends.</li>
    <li>Payments, renewals and refunds are handled by Apple under its terms.</li>
    <li>Pro features may change with updates; we will not remove features from lifetime Pro buyers without offering an equivalent alternative.</li>
  </ul>
  <h2>Use of results</h2>
  <p>Ohmnia Sim is a learning and design tool. Its models are approximations, and results may differ from how real circuits behave. Do not rely on them as the only check for medical, safety-critical or high-voltage equipment. Always verify designs with real tests.</p>
  <h2>Your content</h2>
  <p>Schematics and firmware you create or load remain yours. You are responsible for having the right to use them.</p>
  <h2>Warranty and liability</h2>
  <p>The software is provided “as is”, to the extent permitted by law. We are not liable for indirect damages arising from the use of simulation results. Your mandatory consumer rights, including the statutory guarantee of conformity, are not affected.</p>
  <h2>Third-party components</h2>
  <p>Ohmnia Sim includes avr8js (MIT licence, © Uri Shaked). Full notices are in the app’s guide.</p>
  <h2>Governing law</h2>
  <p>These terms are governed by Italian law. If you are a consumer, you keep the protection of the mandatory laws of your country of residence and may bring proceedings where you live.</p>
  <h2>Contact</h2>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  ''')}
</div>
"""

page("index.html", "Ohmnia Sim — simulatore di circuiti con H(s), SPICE e Arduino",
     "Ohmnia Sim — circuit simulator with H(s), SPICE and Arduino",
     "Circuit simulator for iPhone, iPad and Mac: transfer function H(s), SPICE analyses and cycle-accurate Arduino co-simulation.", HOME)
page("pricing.html", "Prezzi — Ohmnia Sim", "Pricing — Ohmnia Sim", "Ohmnia Sim Free and Pro plans.", PRICING)
page("support.html", "Supporto — Ohmnia Sim", "Support — Ohmnia Sim", "Help and contact for Ohmnia Sim.", SUPPORT)
page("privacy.html", "Privacy — Ohmnia Sim", "Privacy Policy — Ohmnia Sim", "Ohmnia Sim privacy policy.", PRIVACY)
page("terms.html", "Termini d’uso — Ohmnia Sim", "Terms of Use — Ohmnia Sim", "Ohmnia Sim terms of use.", TERMS)
