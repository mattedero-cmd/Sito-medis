#!/usr/bin/env python3
"""Genera le pagine per città di MediS (pulizia vetrate per aziende in Trentino),
le pagine di rimando per gli indirizzi non più usati e la sitemap.

Esegui:  python3 build_seo_pages.py
"""
import json
from datetime import date

SITE = "https://medistn.it"
TODAY = date.today().isoformat()

WA = "https://wa.me/393519878991?text=Ciao%20Matteo%2C%20vorrei%20un%20preventivo%20per%20la%20pulizia%20delle%20vetrate%20della%20mia%20attivit%C3%A0."

TEMPLATE = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>__TITLE__</title>
  <meta name="description" content="__DESC__" />
  <link rel="canonical" href="__SITE__/__SLUG__.html" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#07100f" />
  <meta name="geo.region" content="IT-TN" />
  <meta name="geo.placename" content="__PLACE__" />
  <link rel="icon" href="logo.png" />
  <link rel="apple-touch-icon" href="logo.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="MediS" />
  <meta property="og:locale" content="it_IT" />
  <meta property="og:url" content="__SITE__/__SLUG__.html" />
  <meta property="og:title" content="__TITLE__" />
  <meta property="og:description" content="__DESC__" />
  <meta property="og:image" content="__SITE__/og-image.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="zone.css" />
  <script type="application/ld+json">__JSONLD__</script>
</head>
<body>
  <div class="wrap">
    <header class="top">
      <a class="brand" href="/"><img src="logo.png" alt="" width="42" height="38" /><span>MediS</span></a>
      <a class="top__home" href="/">Torna alla home</a>
    </header>

    <div class="hero">
      <span class="hero__badge">__BADGE__</span>
      <h1>__H1__</h1>
      <p class="lead">__LEAD__</p>
      <div class="cta">
        <a class="btn btn--primary" href="tel:+393519878991">Chiama 351 987 8991</a>
        <a class="btn" href="__WA__" target="_blank" rel="noopener">WhatsApp</a>
        <a class="btn" href="mailto:info@medistn.it?subject=Richiesta%20preventivo%20vetrate">Email</a>
      </div>
    </div>

__BODY__

    <section>
      <h2>In tutto il Trentino</h2>
      <p>__OTHER__</p>
      <div class="zones">__ZONES__</div>
    </section>

    <footer>
      <p>MediS di Deromedis Matteo, Altopiano della Vigolana (TN)<br />
      P. IVA 02581560220<br />
      <a href="/">medistn.it</a> <span aria-hidden="true">|</span> <a href="https://www.instagram.com/8_medis_9/" target="_blank" rel="noopener">Instagram</a></p>
    </footer>
  </div>
</body>
</html>
"""

REDIRECT = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8" />
  <meta http-equiv="refresh" content="0; url=/" />
  <link rel="canonical" href="__SITE__/" />
  <meta name="robots" content="noindex, follow" />
  <title>MediS: pulizia vetrate per aziende in Trentino</title>
</head>
<body>
  <p>Questa pagina è stata spostata. Vai a <a href="/">MediS, pulizia vetrate per aziende in Trentino</a>.</p>
</body>
</html>
"""


def section(title, html):
    return f"    <section>\n      <h2>{title}</h2>\n{html}\n    </section>"


def p(text):
    return f"      <p>{text}</p>"


def ul(items):
    lis = "\n".join(f"        <li>{i}</li>" for i in items)
    return f'      <ul class="list">\n{lis}\n      </ul>'


METODO = (
    p("Lavoro con il metodo classico, vello e tergivetro, che garantisce il risultato migliore, e mi premuro di "
      "sistemare i dettagli lungo i bordi del vetro. Su richiesta pulisco anche infissi e binari.") + "\n" +
    p("Dove la scala non basta uso aste telescopiche con acqua demineralizzata: l’acqua passa attraverso resine a "
      "scambio ionico che tolgono calcare e minerali, così il vetro asciuga senza aloni. Arrivo fino al secondo piano "
      "senza cestello; con tettoie, balconi o vetrate più alte serve un altro tipo di intervento, e quando ci "
      "incontriamo valutiamo insieme come procedere.")
)

PREVENTIVO = p(
    'Chiamami al <a href="tel:+393519878991">351 987 8991</a> oppure scrivimi '
    '<a href="' + WA + '" target="_blank" rel="noopener">su WhatsApp</a>: organizziamo un incontro per conoscerci '
    'e valutare insieme l’intervento, poi ti preparo un preventivo chiaro e senza impegno.'
)

PAGES = [
    {
        "slug": "lavavetri-trento",
        "place": "Trento",
        "h1": "Pulizia vetri e vetrate per aziende a Trento",
        "badge": "Trento e dintorni",
        "title": "Pulizia vetri e vetrate per aziende a Trento | MediS",
        "desc": "Pulizia vetri, vetrate e vetrine per negozi, showroom, hotel e aziende a Trento. Metodo classico, lavori in quota, anche fuori orario.",
        "lead": "Vetrine di negozi, vetrate di showroom, ingressi di hotel e facciate di sedi aziendali: a Trento pulisco le grandi superfici vetrate delle attività, con il metodo classico e un risultato senza aloni.",
        "sections": [
            ("Vetrate pulite per le attività di Trento",
             p("In una città dove tanti negozi si affacciano sulla strada, la vetrina è la prima cosa che un cliente vede. "
               "Un vetro opaco o rigato dà un’impressione trascurata anche al negozio più curato; una vetrata trasparente "
               "fa entrare luce e mette in risalto quello che vendi.") + "\n" +
             p("Parto dall’Altopiano della Vigolana e raggiungo Trento in poco tempo: per questo posso seguire con "
               "regolarità le attività della città, con passaggi programmati e orari concordati.")),
            ("Cosa pulisco a Trento", ul([
                "Vetrine e porte a vetro di negozi",
                "Grandi vetrate di showroom e concessionarie",
                "Ingressi, sale e dehors in vetro di hotel, bar e ristoranti",
                "Facciate vetrate e ingressi di rappresentanza di sedi aziendali",
                "Infissi e binari, su richiesta",
                "Rimozione di adesivi e calcare dal vetro, dove possibile",
            ])),
            ("Il metodo", METODO + "\n" + p("<a href=\"pulizia-vetri-trentino.html\">Scopri come lavoro nella pulizia dei vetri</a>.")),
            ("Anche prima dell’apertura", p(
                "Per non disturbare i tuoi clienti posso lavorare prima dell’apertura, la sera o nel giorno di chiusura: "
                "basta programmare insieme l’intervento. Puoi scegliere un passaggio singolo oppure una frequenza fissa, "
                "per esempio ogni mese o a ogni cambio di stagione.")),
            ("Non solo vetri", p(
                "Per migliorare l’immagine del tuo negozio mi occupo anche di <a href=\"riqualificazione-interni-trento.html\">riqualificazione interni</a>, con pellicole "
                "decorative che rinnovano banconi, porte, pareti e reception senza smontare nulla, e di "
                "<a href=\"pellicole-per-vetri-trento.html\">pellicole per vetri</a> solari, privacy e di sicurezza. "
                "<a href=\"/#cosa-faccio\">Scopri tutti i servizi</a>.")),
            ("Conosciamoci", PREVENTIVO),
        ],
        "other": "Oltre a Trento lavoro con le attività di tutta la provincia, dalla Vallagarina alla Valsugana.",
    },
    {
        "slug": "lavavetri-rovereto",
        "place": "Rovereto",
        "h1": "Pulizia vetri e vetrate per aziende a Rovereto",
        "badge": "Rovereto e Vallagarina",
        "title": "Pulizia vetri e vetrate per aziende a Rovereto | MediS",
        "desc": "Pulizia vetri, vetrate e vetrine per negozi, showroom, hotel e aziende a Rovereto e in Vallagarina. Metodo classico, anche fuori orario.",
        "lead": "A Rovereto e in Vallagarina mi occupo della pulizia dei vetri e delle superfici vetrate di negozi, showroom, attività ricettive e aziende: vetrine trasparenti e ingressi in ordine, con interventi singoli o programmati.",
        "sections": [
            ("Per le attività di Rovereto e della Vallagarina",
             p("Dalle vetrine del centro alle grandi vetrate delle zone commerciali, ogni attività ha esigenze diverse: "
               "c’è chi ha bisogno di una vetrina sempre perfetta per i clienti e chi di una pulizia periodica di superfici "
               "ampie, anche su più livelli.") + "\n" +
             p("Per le attività di Rovereto organizzo volentieri passaggi programmati: concordiamo una volta la frequenza "
               "e gli orari, e poi penso io a tutto, senza che tu debba chiamarmi ogni volta.")),
            ("Le superfici che curo", ul([
                "Vetrine su strada e ingressi di negozi",
                "Vetrate di showroom, concessionarie e spazi espositivi",
                "Vetrate di hotel, ristoranti e palestre",
                "Facciate e ingressi di sedi aziendali, fino al secondo piano senza cestello",
                "Infissi e binari, su richiesta",
                "Vecchi adesivi e calcare sul vetro, dove si possono togliere",
            ])),
            ("Metodo classico e lavori in quota", METODO + "\n" + p("<a href=\"pulizia-vetri-trentino.html\">Scopri come lavoro nella pulizia dei vetri</a>.")),
            ("Orari che non disturbano", p(
                "Posso intervenire prima dell’apertura, la sera o nel giorno di chiusura: il lavoro si fa quando il "
                "negozio è vuoto e i tuoi clienti trovano le vetrate già pulite.")),
            ("Rinnovare l’immagine del negozio", p(
                "Oltre alla pulizia propongo la <a href=\"riqualificazione-interni-trento.html\">riqualificazione interni</a> con pellicole decorative effetto legno, pietra, "
                "metallo o colore, e <a href=\"pellicole-per-vetri-trento.html\">pellicole per vetri</a>: a controllo solare "
                "per gli spazi esposti al sole, privacy e di sicurezza. <a href=\"/#cosa-faccio\">Vedi tutti i servizi</a>.")),
            ("Conosciamoci", PREVENTIVO),
        ],
        "other": "Oltre a Rovereto e alla Vallagarina lavoro con le attività di tutta la provincia di Trento.",
    },
    {
        "slug": "pulizia-vetri-trentino",
        "images": [{"@type": "ImageObject", "contentUrl": "https://medistn.it/img/lavori/pulizia-vetrate-terrazza-ristorante-montagna.jpg", "name": "Vetrate scorrevoli di un ristorante in quota", "description": "Vetrate scorrevoli pulite sulla terrazza di un ristorante di montagna, con le montagne riflesse nel vetro", "width": 1600, "height": 1200, "creator": {"@type": "Person", "name": "Matteo Deromedis"}, "copyrightHolder": {"@type": "Organization", "name": "MediS"}}, {"@type": "ImageObject", "contentUrl": "https://medistn.it/img/lavori/pulizia-vetrata-timpano-baita.jpg", "name": "Vetrata del timpano, un lavoro in quota", "description": "Grande vetrata triangolare del timpano di una baita in pietra, pulita in quota", "width": 1200, "height": 1600, "creator": {"@type": "Person", "name": "Matteo Deromedis"}, "copyrightHolder": {"@type": "Organization", "name": "MediS"}}, {"@type": "ImageObject", "contentUrl": "https://medistn.it/img/lavori/pulizia-vetrate-scorrevoli-ristorante-giardino.jpg", "name": "Vetrate sul dehors di un ristorante", "description": "Grandi vetrate scorrevoli pulite di un ristorante con dehors e giardino", "width": 1600, "height": 1200, "creator": {"@type": "Person", "name": "Matteo Deromedis"}, "copyrightHolder": {"@type": "Organization", "name": "MediS"}}, {"@type": "ImageObject", "contentUrl": "https://medistn.it/img/lavori/pulizia-vetrata-scorrevole-tutto-vetro.jpg", "name": "Vetrata a tutta altezza senza telaio", "description": "Vetrata scorrevole a tutta altezza senza telaio, pulita, affacciata sulle montagne", "width": 1200, "height": 1600, "creator": {"@type": "Person", "name": "Matteo Deromedis"}, "copyrightHolder": {"@type": "Organization", "name": "MediS"}}, {"@type": "ImageObject", "contentUrl": "https://medistn.it/img/lavori/pulizia-vetrate-verande-circolo-tennis.jpg", "name": "Verande vetrate di un circolo tennis", "description": "Verande vetrate della club house di un circolo tennis, pulite", "width": 1600, "height": 1200, "creator": {"@type": "Person", "name": "Matteo Deromedis"}, "copyrightHolder": {"@type": "Organization", "name": "MediS"}}, {"@type": "ImageObject", "contentUrl": "https://medistn.it/img/lavori/pulizia-parete-vetrata-interna.jpg", "name": "Parete vetrata interna", "description": "Parete vetrata interna con telaio scuro, pulita senza aloni", "width": 1200, "height": 1600, "creator": {"@type": "Person", "name": "Matteo Deromedis"}, "copyrightHolder": {"@type": "Organization", "name": "MediS"}}],
        "place": "Trentino",
        "h1": "Pulizia vetri e vetrate per aziende in Trentino",
        "badge": "Metodo classico e lavori in quota",
        "title": "Pulizia vetri per aziende in Trentino: il metodo | MediS",
        "desc": "Pulizia vetri e vetrate per negozi, showroom, hotel e aziende in Trentino: vello e tergivetro, lavori in quota fino al 2° piano, adesivi e calcare.",
        "service_type": "Pulizia vetri per aziende",
        "offers": ["Pulizia vetrine e porte a vetro", "Pulizia vetrate di showroom e concessionarie", "Pulizia facciate vetrate e ingressi",
                   "Pulizia infissi e binari", "Rimozione adesivi e decori dal vetro", "Decalcificazione del vetro", "Passaggi di pulizia programmati"],
        "lead": "Vetrine, vetrate di showroom, ingressi di hotel e facciate di sedi aziendali: le grandi superfici vetrate sono il mio lavoro principale. Le pulisco con il metodo classico, vello e tergivetro, che garantisce il risultato migliore; dove la scala non basta uso aste ad acqua demineralizzata.",
        "sections": [
            ("Cosa pulisco", ul([
                "Vetrine e porte a vetro di negozi",
                "Grandi vetrate di showroom, concessionarie e spazi espositivi",
                "Ingressi, sale e dehors in vetro di hotel, bar e ristoranti",
                "Pareti vetrate di palestre e centri sportivi",
                "Facciate vetrate e ingressi di rappresentanza di sedi aziendali",
                "Infissi e binari, su richiesta",
            ])),
            ("Alcuni lavori", p("Ristoranti in quota, baite, circoli sportivi e pareti interne: alcune delle vetrate che ho pulito in Trentino.") + "\n" +
             '      <div class="gallery" id="lavori">\n' + "        <figure class=\"gallery__item\"><picture><source type=\"image/webp\" srcset=\"img/lavori/pulizia-vetrate-terrazza-ristorante-montagna-800.webp 800w, img/lavori/pulizia-vetrate-terrazza-ristorante-montagna.webp 1600w\" sizes=\"(min-width: 760px) 360px, 50vw\" /><img src=\"img/lavori/pulizia-vetrate-terrazza-ristorante-montagna.jpg\" width=\"1600\" height=\"1200\" alt=\"Vetrate scorrevoli pulite sulla terrazza di un ristorante di montagna, con le montagne riflesse nel vetro\" loading=\"eager\" decoding=\"async\" /></picture><figcaption>Vetrate scorrevoli di un ristorante in quota</figcaption></figure>\n        <figure class=\"gallery__item\"><picture><source type=\"image/webp\" srcset=\"img/lavori/pulizia-vetrata-timpano-baita-800.webp 800w, img/lavori/pulizia-vetrata-timpano-baita.webp 1200w\" sizes=\"(min-width: 760px) 360px, 50vw\" /><img src=\"img/lavori/pulizia-vetrata-timpano-baita.jpg\" width=\"1200\" height=\"1600\" alt=\"Grande vetrata triangolare del timpano di una baita in pietra, pulita in quota\" loading=\"lazy\" decoding=\"async\" /></picture><figcaption>Vetrata del timpano, un lavoro in quota</figcaption></figure>\n        <figure class=\"gallery__item\"><picture><source type=\"image/webp\" srcset=\"img/lavori/pulizia-vetrate-scorrevoli-ristorante-giardino-800.webp 800w, img/lavori/pulizia-vetrate-scorrevoli-ristorante-giardino.webp 1600w\" sizes=\"(min-width: 760px) 360px, 50vw\" /><img src=\"img/lavori/pulizia-vetrate-scorrevoli-ristorante-giardino.jpg\" width=\"1600\" height=\"1200\" alt=\"Grandi vetrate scorrevoli pulite di un ristorante con dehors e giardino\" loading=\"lazy\" decoding=\"async\" /></picture><figcaption>Vetrate sul dehors di un ristorante</figcaption></figure>\n        <figure class=\"gallery__item\"><picture><source type=\"image/webp\" srcset=\"img/lavori/pulizia-vetrata-scorrevole-tutto-vetro-800.webp 800w, img/lavori/pulizia-vetrata-scorrevole-tutto-vetro.webp 1200w\" sizes=\"(min-width: 760px) 360px, 50vw\" /><img src=\"img/lavori/pulizia-vetrata-scorrevole-tutto-vetro.jpg\" width=\"1200\" height=\"1600\" alt=\"Vetrata scorrevole a tutta altezza senza telaio, pulita, affacciata sulle montagne\" loading=\"lazy\" decoding=\"async\" /></picture><figcaption>Vetrata a tutta altezza senza telaio</figcaption></figure>\n        <figure class=\"gallery__item\"><picture><source type=\"image/webp\" srcset=\"img/lavori/pulizia-vetrate-verande-circolo-tennis-800.webp 800w, img/lavori/pulizia-vetrate-verande-circolo-tennis.webp 1600w\" sizes=\"(min-width: 760px) 360px, 50vw\" /><img src=\"img/lavori/pulizia-vetrate-verande-circolo-tennis.jpg\" width=\"1600\" height=\"1200\" alt=\"Verande vetrate della club house di un circolo tennis, pulite\" loading=\"lazy\" decoding=\"async\" /></picture><figcaption>Verande vetrate di un circolo tennis</figcaption></figure>\n        <figure class=\"gallery__item\"><picture><source type=\"image/webp\" srcset=\"img/lavori/pulizia-parete-vetrata-interna-800.webp 800w, img/lavori/pulizia-parete-vetrata-interna.webp 1200w\" sizes=\"(min-width: 760px) 360px, 50vw\" /><img src=\"img/lavori/pulizia-parete-vetrata-interna.jpg\" width=\"1200\" height=\"1600\" alt=\"Parete vetrata interna con telaio scuro, pulita senza aloni\" loading=\"lazy\" decoding=\"async\" /></picture><figcaption>Parete vetrata interna</figcaption></figure>\n" + '      </div>'),
            ("Pulizia del vetro con il metodo classico", p(
                "Da terra e dove arrivo con la scala lavoro con vello e tergivetro: il vello scioglie lo sporco, il "
                "tergivetro lo porta via. È il metodo classico, quello che garantisce il risultato migliore su vetrine e "
                "vetrate.") + "\n" +
             p("Mi premuro di sistemare i dettagli lungo i bordi del vetro, dove lo sporco e le gocce restano più spesso: "
               "è lì che si vede la differenza tra un vetro lavato e un vetro pulito davvero. Su richiesta pulisco anche "
               "infissi e binari.")),
            ("In quota: aste ad acqua demineralizzata", p(
                "Dove la scala non basta uso aste telescopiche con una spazzola in cima, da cui esce acqua demineralizzata. "
                "L’acqua del rubinetto contiene calcare e minerali che, asciugando, lasciano aloni; io la faccio passare "
                "attraverso resine a scambio ionico che li trattengono, così sul vetro arriva acqua pura che asciuga senza "
                "segni e senza detergenti.") + "\n" +
             p("Con le aste arrivo fino al secondo piano senza bisogno del cestello.")),
            ("Quando le aste non bastano", p(
                "Le aste sono pensate per i lavori in quota, ma non sostituiscono sempre il lavoro con il cestello: servono "
                "spazio a terra sotto la vetrata e un accesso libero. Con tettoie, tende e balconi o vetrate oltre il secondo "
                "piano serve un altro tipo di intervento.") + "\n" +
             p("Quando ci incontriamo guardiamo insieme le tue vetrate e scegliamo la soluzione giusta, senza promesse "
               "che non si possono mantenere.")),
            ("Adesivi, decori e calcare", p(
                "Mi occupo anche di rimuovere vecchi adesivi e decori dal vetro e di decalcificarlo dove possibile. "
                "Non è sempre una passata in più: l’acido non si può usare su ogni vetro e anche l’asportazione per "
                "abrasione ha dei limiti. Per questo valuto ogni caso di persona e ti dico con onestà che risultato "
                "aspettarti.")),
            ("Una volta o con passaggi programmati", p(
                "Una vetrina su una strada trafficata si sporca molto prima di una vetrata interna. Puoi chiamarmi per un "
                "intervento singolo oppure scegliere passaggi programmati, per esempio ogni mese o a ogni cambio di stagione: "
                "concordiamo la frequenza e organizzo io gli interventi.") + "\n" +
             p("Posso lavorare anche prima dell’apertura, la sera o nel giorno di chiusura, così i tuoi clienti trovano le "
               "vetrate già pulite.")),
            ("Come lavoro", ul([
                "<strong>Mi scrivi o mi chiami</strong> e fissiamo un appuntamento",
                "<strong>Ci incontriamo</strong>: vedo le vetrate e capisco di cosa ha bisogno la tua attività",
                "<strong>Preventivo chiaro</strong>, senza impegno e senza sorprese a lavoro finito",
                "<strong>Vengo e pulisco</strong>, quando ti è più comodo",
            ])),
            ("Per chi lavoro", p(
                "Negozi e vetrine, showroom e concessionarie, hotel e ristoranti, palestre e centri sportivi, sedi aziendali "
                "e spazi commerciali: attività con grandi superfici vetrate, dove un vetro pulito si nota subito. "
                "Lavoro in tutto il Trentino: vedi anche la <a href=\"lavavetri-trento.html\">pulizia vetrate a Trento</a> "
                "e la <a href=\"lavavetri-rovereto.html\">pulizia vetrate a Rovereto</a>.")),
            ("Conosciamoci", PREVENTIVO),
        ],
        "other": "Oltre alla pulizia vetrate mi occupo di <a href=\"riqualificazione-interni-trento.html\">riqualificazione interni</a> e di <a href=\"pellicole-per-vetri-trento.html\">pellicole per vetri</a>.",
    },
    {
        "slug": "pellicole-per-vetri-trento",
        "place": "Trento",
        "h1": "Pellicole per vetri a Trento e in Trentino",
        "badge": "Solari, privacy, sicurezza e grafiche",
        "title": "Pellicole per vetri a Trento: solari, privacy e sicurezza | MediS",
        "desc": "Pellicole per vetrate di negozi, showroom e aziende in Trentino: controllo solare, privacy, sicurezza e applicazione di grafiche per vetrine.",
        "service_type": "Applicazione pellicole per vetri",
        "offers": ["Pellicole a controllo solare", "Pellicole privacy", "Pellicole di sicurezza", "Applicazione grafiche per vetrine"],
        "lead": "Una pellicola applicata sul vetro esistente cambia il modo in cui una vetrata lavora per la tua attività: meno calore, più riservatezza, più sicurezza o una vetrina che comunica. Senza sostituire il vetro e senza lavori di muratura.",
        "sections": [
            ("Pellicole a controllo solare", p(
                "Sulle vetrate esposte al sole riducono il calore che entra e l’abbagliamento, e filtrano i raggi solari "
                "che con il tempo fanno scolorire prodotti in vetrina, arredi e pavimenti. Gli ambienti restano più "
                "luminosi e piacevoli anche d’estate, per chi ci lavora e per i clienti.") + "\n" +
             ul([
                "Vetrine e showroom esposti a sud o a ovest",
                "Sale, ingressi e reception con grandi vetrate",
                "Spazi dove il sole sugli schermi o sui banconi dà fastidio",
             ])),
            ("Pellicole privacy", p(
                "Satinate, con l’effetto di un vetro smerigliato: tengono riservati gli spazi senza "
                "togliere luce. Si possono applicare su tutta la superficie o solo in una fascia, così chi passa non vede "
                "dentro ma la vetrata resta luminosa.") + "\n" +
             ul([
                "Vetrate su strada di studi, ambulatori e spazi di consulenza",
                "Zone riservate, retro del negozio, spogliatoi e servizi",
                "Pareti vetrate interne che dividono gli ambienti",
             ])),
            ("Pellicole di sicurezza", p(
                "Se il vetro si rompe, la pellicola di sicurezza trattiene i frammenti invece di lasciarli cadere: un "
                "aiuto concreto dove passano clienti e personale, su vetrine, porte a vetro e vetrate ad altezza "
                "d’uomo.")),
            ("Grafiche per vetrine", p(
                "Applico vetrofanie e grafiche adesive con logo, orari, scritte e promozioni. Tu, la tua agenzia o la tua "
                "tipografia mi fornite la grafica pronta; io la applico con cura e senza difetti, così la "
                "vetrina comunica in modo pulito e professionale.")),
            ("Interno o esterno?", p(
                "Dipende dal tipo di vetro, da come è esposto e dalla pellicola scelta: alcune vanno applicate sul lato "
                "interno, altre funzionano meglio all’esterno. Lo valutiamo insieme caso per caso, durante il sopralluogo.")),
            ("Il vantaggio di chi pulisce vetri", p(
                "Una pellicola dura e si vede bella solo se il vetro sotto è perfettamente pulito: polvere, calcare o "
                "residui restano intrappolati per sempre. Pulire vetrate è il mio lavoro di tutti i giorni, per questo "
                "preparo il vetro con la stessa cura che metto nella pulizia, prima di ogni applicazione.") + "\n" +
             p("Posso lavorare anche prima dell’apertura, la sera o nel giorno di chiusura, per non fermare la tua attività.")),
            ("Conosciamoci", PREVENTIVO),
        ],
        "other": "Applico pellicole per vetri a Trento, Rovereto e in tutta la provincia. Mi occupo anche di pulizia vetrate e di <a href=\"riqualificazione-interni-trento.html\">riqualificazione interni</a>.",
    },
    {
        "slug": "riqualificazione-interni-trento",
        "place": "Trento",
        "h1": "Riqualificazione interni per negozi a Trento e in Trentino",
        "badge": "Pellicole decorative per arredi e superfici",
        "title": "Riqualificazione interni per negozi a Trento | MediS",
        "desc": "Rinnova banconi, porte, pareti e arredi di negozi e hotel con pellicole decorative Cover Styl’ effetto legno, pietra, metallo e tessuto. Trentino.",
        "service_type": "Riqualificazione interni con pellicole decorative",
        "offers": ["Rivestimento di banconi e reception", "Rivestimento di porte e pareti", "Rivestimento di arredi ed espositori", "Rivestimento di cucine e banconi bar", "Rivestimento di ascensori, colonne e soffitti"],
        "lead": "Il tuo negozio ha un bancone segnato, porte superate o arredi che non rispecchiano più la tua immagine? Con le pellicole decorative Cover Styl’ li rinnovo senza smontarli e senza cantiere: cambiano aspetto in poco tempo, restano al loro posto. Dal singolo negozio fino ai grandi cantieri come gli alberghi.",
        "sections": [
            ("Perché riqualificare con le pellicole", p(
                "Sostituire un bancone, rifare una parete o cambiare le porte significa demolire, smaltire, aspettare e "
                "spesso chiudere. Le pellicole decorative si applicano direttamente sulle superfici esistenti: "
                "un’alternativa pulita e veloce alla sostituzione, con pochi disagi per la tua attività.") + "\n" +
             p("È il modo più semplice per dare un volto nuovo al negozio, adeguarlo a un nuovo marchio o semplicemente "
               "farlo sembrare curato come merita.")),
            ("Cosa posso rinnovare", ul([
                "Banconi, casse e reception",
                "Porte, infissi e pareti, anche in cartongesso",
                "Mobili, espositori, scaffali e tavoli",
                "Cucine, banconi bar, frigoriferi e vetrine refrigerate",
                "Interni e porte di ascensori",
                "Colonne, pilastri e soffitti",
            ])),
            ("Le finiture", ul([
                "<strong>Legno</strong>, nelle diverse essenze e tonalità",
                "<strong>Pietra e marmo</strong>, compreso l’effetto cemento",
                "<strong>Metallo</strong>: acciaio, ottone, finiture spazzolate",
                "<strong>Tinta unita</strong>, opaca o lucida",
                "<strong>Pelle e tessuto</strong>, per superfici calde al tatto e alla vista",
            ]) + "\n" + p("Lavoro con le pellicole architettoniche Cover Styl’, con centinaia di finiture realistiche. "
                "<a href=\"https://coverstyl.com/it/collection/\" target=\"_blank\" rel=\"noopener\">Sfoglia tutte le finiture Cover Styl’</a> "
                "per farti un’idea; al primo incontro le guardiamo insieme sul catalogo e scegli quella giusta per il tuo locale.")),
            ("Anche grandi cantieri", p(
                "Grazie alla collaborazione diretta con Blu Sign, partner storico di Cover Styl’, posso gestire "
                "anche cantieri di grandi dimensioni, come la riqualificazione di un albergo: camere, corridoi, porte, "
                "reception e aree comuni, con materiali disponibili nelle quantità che servono.")),
            ("Per chi lavoro", ul([
                "Negozi e boutique che vogliono rinnovare l’immagine",
                "Hotel e alberghi, anche per cantieri di grandi dimensioni",
                "Bar e ristoranti: banconi, sale, cucine",
                "Showroom e spazi espositivi",
                "Palestre, studi e spazi aperti al pubblico",
            ])),
            ("Come lavoro", ul([
                "<strong>Ci incontriamo</strong>: vedo il locale, capisco cosa vuoi ottenere e ti mostro il catalogo",
                "<strong>Scegliamo insieme</strong> superfici e finiture",
                "<strong>Preventivo chiaro</strong>, senza impegno",
                "<strong>Applicazione</strong>: preparo le superfici e applico le pellicole con cura e senza difetti",
            ])),
            ("Vetrine e interni, un solo referente", p(
                "Oltre alla riqualificazione mi occupo di <a href=\"/#cosa-faccio\">pulizia vetrate</a> e di "
                "<a href=\"pellicole-per-vetri-trento.html\">pellicole per vetri</a>: puoi affidare a una sola persona "
                "tutto quello che i clienti vedono del tuo negozio, dalla vetrina al bancone.")),
            ("Conosciamoci", PREVENTIVO),
        ],
        "other": "Rinnovo negozi e locali a Trento, Rovereto e in tutta la provincia.",
    },
]

# Indirizzi non più usati: rimandano alla home
REDIRECTS = [
    "lavavetri-pergine-valsugana",
    "lavavetri-altopiano-della-vigolana",
    "pulizia-pannelli-fotovoltaici-trentino",
]


def jsonld(page):
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "Service",
        "serviceType": page.get("service_type", "Pulizia vetrate per aziende"),
        "name": page["h1"],
        "description": page["desc"],
        "areaServed": [
            {"@type": "City", "name": page["place"]},
            {"@type": "AdministrativeArea", "name": "Trentino"},
        ],
        "audience": {"@type": "BusinessAudience", "name": "Negozi, showroom, hotel, ristoranti e aziende"},
        "url": f'{SITE}/{page["slug"]}.html',
        **({"image": page["images"]} if page.get("images") else {}),
        **({"hasOfferCatalog": {"@type": "OfferCatalog", "name": page["h1"], "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": o}} for o in page["offers"]]}}
           if page.get("offers") else {}),
        "provider": {"@id": f"{SITE}/#business", "@type": "LocalBusiness", "name": "MediS",
                     "telephone": "+39 351 987 8991", "email": "info@medistn.it", "url": f"{SITE}/",
                     "image": f"{SITE}/og-image.png", "areaServed": "Trentino"},
    }, ensure_ascii=False, indent=2)


def zones_links(current):
    links = ['<a href="/">Home: tutti i servizi</a>']
    for q in PAGES:
        if q["slug"] != current:
            links.append(f'<a href="{q["slug"]}.html">{q["h1"]}</a>')
    return "\n        ".join(links)


def render(page):
    body = "\n\n".join(section(t, h) for t, h in page["sections"])
    repl = {
        "__TITLE__": page["title"], "__DESC__": page["desc"], "__SITE__": SITE, "__SLUG__": page["slug"],
        "__PLACE__": page["place"], "__BADGE__": page["badge"], "__H1__": page["h1"], "__LEAD__": page["lead"],
        "__BODY__": body, "__ZONES__": zones_links(page["slug"]), "__OTHER__": page["other"],
        "__JSONLD__": jsonld(page), "__WA__": WA,
    }
    html = TEMPLATE
    for k, v in repl.items():
        html = html.replace(k, v)
    return html


def main():
    for page in PAGES:
        with open(f'{page["slug"]}.html', "w", encoding="utf-8") as f:
            f.write(render(page))
        print("scritta", page["slug"] + ".html")
    for slug in REDIRECTS:
        with open(f"{slug}.html", "w", encoding="utf-8") as f:
            f.write(REDIRECT.replace("__SITE__", SITE))
        print("rimando", slug + ".html")

    imgs = {p["slug"]: [i["contentUrl"] for i in p.get("images", [])] for p in PAGES}
    home_imgs = next((imgs[k] for k in imgs if imgs[k]), [])
    urls = [(f"{SITE}/", "1.0", home_imgs)] + [(f'{SITE}/{p["slug"]}.html', "0.8", imgs[p["slug"]]) for p in PAGES]
    items = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>monthly</changefreq>\n"
        f"    <priority>{pr}</priority>\n"
        + "".join(f"    <image:image><image:loc>{i}</image:loc></image:image>\n" for i in im)
        + "  </url>" for u, pr, im in urls)
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
                f"{items}\n</urlset>\n")
    print("scritta sitemap.xml")


if __name__ == "__main__":
    main()
