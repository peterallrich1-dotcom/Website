# Akquise: personalisierte Entwürfe

Pro Firma liegt ein Datensatz in `clients/<kürzel>.json`. `python3 build.py` baut daraus je eine Seite `<kürzel>/index.html` aus `template.html`.
Die Entwürfe nutzen Film-Frames und Schriften aus `../velaro/`, dieser Ordner muss also mit online stehen (z. B. GitHub Pages für das ganze Repo).

Jede Seite trägt unten den festen Hinweis „Designentwurf, nicht die offizielle Website" und `noindex`. Inhalte stammen von der jeweiligen Firmen-Website (Stand November 2026); es werden keine Logos oder Bilder der Firmen verwendet.

## Neue Firma anlegen
1. `clients/junker.json` kopieren, Felder anpassen (Name, Akzentfarbe, Texte, Projekte, Kontakt). `*Wort*` setzt das Akzentwort kursiv.
2. `python3 build.py <kürzel>`
3. E-Mail als Entwurf anlegen, Link zur Demo einsetzen, prüfen, selbst senden.

## Stand der Recherche (12.11.2026)
911 Firmen-Websites aus Gelbe-Seiten-Einträgen (Immobilienmakler, Bauträger) in 52 Orten in Süddeutschland automatisch geprüft, die auffälligsten per Screenshot angesehen.

| Firma | Ort | Website | Befund | Entwurf | Mail |
|---|---|---|---|---|---|
| Junker GmbH Wohnbau + Immobilien | Friedrichshafen | junker-wohnbau.de | feste Breite, nicht mobil, sehr alte Optik; Bauträger, 500+ Einheiten | `junker/` | gesendet 12.11.2026 |
| zbz Wohnen GmbH | Germering | zbz-wohnen.de | schmale, kleine Darstellung; Architekten-Bauträger | `zbz/` | gesendet 12.11.2026 |
| STREAM GmbH | Starnberg | stream-online.com | NetObjects Fusion 7.5, nicht mobil; Hausverwaltung | `stream/` | gesendet 12.11.2026 |
| RÜBA Immobiliengruppe | München | rueba.com | sehr alt, nicht mobil; Bauträger seit 1978 | `rueba/` | gesendet 12.11.2026 |
| LMI Immobilien & Hausverwaltung KG | Seefeld / Andechs | lmi-immobilien.de | sehr alt, nicht mobil | `lmi/` | gesendet 12.11.2026 |
| Steiner Immobilien GmbH | Garmisch-Partenkirchen | steiner-immo.de | gedrängt, alte Optik; Makler seit 55+ Jahren | `steiner/` | gesendet 12.11.2026 |
| Fahrländer Immobilien | Freiburg | fahrlaender-immobilien.de | alte Optik; Makler seit 1973 | `fahrlaender/` | gesendet 12.11.2026 |
| Licker Immobilien GmbH | Ludwigsburg | licker.de | ältere Optik, feste Breite | `licker/` | gesendet 12.11.2026 |
| Das Haus mit Pfiff Bauträger GmbH | Baierbrunn | breckerbohm.de | alte Optik, sichtbare Debug-Leiste | `breckerbohm/` | gesendet 12.11.2026 |
| Martin Weiß Immobilien | München | martin-weiss-immobilien.de | schlichte, ältere Optik | `martin-weiss/` | gesendet 12.11.2026 |
| Max Neuner Immobilien | Garmisch-Partenkirchen | maxneuner-immobilien.de | sehr karg | `maxneuner/` | gesendet 12.11.2026 |
| Holz & Stein GmbH | Traunstein | holzundstein.com | feste Breite, alte Optik | `holzundstein/` | gesendet 12.11.2026 |
| Goldmann & Partner | Starnberg | goldmann-partner.de | ältere Optik; Gewerbeimmobilien | `goldmann/` | gesendet 12.11.2026 |
| Architekt Dieter Ankerne | Puchheim | architekt-ankerne.de | sehr alte Optik | `ankerne/` | gesendet 12.11.2026 |
| Architektur Achim Hildebrand | Friedrichshafen | architektur-hildebrand.de | Grafik-Navigation, Dateien von 2015 | `hildebrand/` | gesendet 12.11.2026 |
| Arnes Hausverwaltung GmbH | Gaggenau / Stuttgart | arnes-hv.de | Baukasten, alte Optik | `arnes/` | gesendet 12.11.2026 |
| BMI Immobilienmanagement GmbH | Münsing | bmi-im.de | Copyright 2014 | `bmi/` | gesendet 12.11.2026 |
| CS Hausverwaltung | Böblingen | cshausverwaltung.de | Baukasten, alte Optik | `cs/` | gesendet 12.11.2026 |
| Bienek Immobilien Management | Heidelberg | heidelberg-immobilien-bienek.de | Gerüst von 2009 | `bienek/` | gesendet 12.11.2026 |
| Immobilienverwaltung Graf | Piding | iv-graf.de | sehr alte Optik | `graf/` | gesendet 12.11.2026 |
| Architekturbüro Lehmann & Schiefer | Lauffen a. N. | lehmann-schiefer.de | nur eine Visitenkarte, Copyright 2005 | `lehmann-schiefer/` | gesendet 12.11.2026 |
| YK Architektur | Kornwestheim | yk-architektur.de | alte Optik, Projekte als Liste | `yk/` | gesendet 12.11.2026 |

Weitere geprüfte Kandidaten (noch ohne Entwurf): Max Neuner Gewerbe- und Wohnimmobilien (Garmisch-Partenkirchen, maxneuner-immobilien.de, sehr karg), Ritter Bauträger & Immobilien GmbH (Deisenhofen, ritter-bautraeger.de, mittel), Rainer Beger Immobilien und Wohnbau (Lindau, immobilien-beger.de, mittel).
Nicht geeignet, weil bereits modern: Locate Immobilien, Kern Bau, Loibl Bau, Füsser, BMI.

## Sammelversand mit dem Velaro-Beispiel (13.11.2026)

Ein Link für alle: https://peterallrich1-dotcom.github.io/Website/velaro/ – kein eigener Entwurf je Firma, Preis 990 €.

Mit geprüfter Beobachtung zur eigenen Website: anton-steininger.de, rinne-emv.de (beide nicht für Smartphones ausgelegt), huebner-vv.de (Copyright 2014), gbg-stadtamhof.de (Copyright 2016).

Allgemeine Mail: locate-immobilien.com, immobilien-piesch.de, remaon.de, goldwasser-immobilien.de, akurat.net, stege-immo.de, hahn-keller.com, langmayer-immobilien.de, dsimmoservice.de, housemaster24.de, immobauprojekt.com, hoschka-immo.de, draexl-immobilien.de, ingvest.de, dragon24.de, bausolide.de, 1516-immobilien.de, immobilien-bausch.de, hvi.immo, bvgiesing.de, bayerische-wohnungsbau.de, barth-architekten.de, twiehaus.de, architektur-berthold.de, hv-minerva.de, img-hv.de, wohnbaureichenhall.de, werkraum-a.net, jenkel-architekten.de, ebh-architekten.de, tolnai-immo.de, medwohnbau.de.

Diese 36 Firmen nicht noch einmal anschreiben.

## Entscheidungen (13.11.2026)

**Muster-Erstmail (freigegeben, Vorlage für jede Firma).** Nur echte Beobachtungen von der Firmen-Website, kein Objekt erfinden.

> Betreff: Eine Website-Idee für {Firma}
>
> Guten Tag {Vorname Nachname},
>
> auf Ihrer Seite habe ich {konkretes Objekt/Detail von der Website} gesehen. So ein Objekt würde ich nicht als Foto zeigen, sondern als Film, der beim Scrollen durch das Haus fliegt.
>
> So sieht eine meiner Websites aus:
> [Hier klicken und das Beispiel ansehen]
>
> Welche Bilder, Videos und Texte zu sehen sind, entscheiden allein Sie, zum Beispiel {Bezug}.
>
> Ich würde mich freuen, wenn Ihnen das Beispiel gefällt.
>
> Peter Allrich

- Keine Nachfass-Mails. Jede Firma bekommt genau eine Mail.
- Antwortvorlagen erst schreiben, wenn eine echte Antwort da ist.
- Kein eigenes Stilprofil nötig, die Muster-Mail ist der Maßstab.
- Preise: Start 990 € (voll personalisierte Seite mit Scroll-Video oben), Plus 1.490 € (Extras: mehr Videos, aufwendigere Darstellung, 3D, mehrere Bereiche), Hosting inkl. Pflege 29 €/Monat (Hosting, Domain und kleine Änderungen immer enthalten; Kosten für Peter ca. 1 €/Monat über Cloudflare Pages). Graf: 990 € plus 29 €/Monat, ohne Hinweis auf „erster Kunde“ oder Rabatt.
- Versand Montag bis Samstag, kein Versand am Sonntag.
- Eigene Absender-Domain mit SPF/DKIM/DMARC erst nach dem ersten Verkauf. Bis dahin Gmail, höchstens 30 bis 40 Mails am Tag.

## Versand 14.11.2026 (ganz Deutschland + Wien)

40 Firmen (34 Makler/Verwalter/Bauträger, 4 Architekten, 2 in Wien), Quelle: Gelbe Seiten und Herold, inhabergeführt, Name aus dem Impressum geprüft. Jede Mail mit eigenem ersten Satz zu einem konkreten Objekt oder Schwerpunkt der Firma, Link zu /Website/velaro/, ohne Preis. Versand in 4 Durchgängen à 10 (10:00, 11:30, 13:00, 14:00 Uhr), keine Rückläufer.

richardemaier.de, flachsbarthkullick.de, wiegand-immobilien.de, merzenich.de, immobilien-demski.de, michaelruland.de, schneider-immobilien.com, dr-reise-immobilien.de, immosax.de, wilbrand-immobilien.de, strassberger.de, fredebeul-immobilien.de, haeuser-simmen.de, thyzel-immobilien.de, koppius-schwartz.de, tofa-immo.com, epunktimmobilien.com, weyel-immobilien.de, kallen.de, proficon-immobilien.de, immofinanzvp.de, werz-immobilien.de, eden-ehbrecht-immobilien.de, architektin-im-wasserturm.de, aip-immobilien.de, rehm-immobilien.de, kotschenreuther24.de, gick-architekten.de, fassbender-immobilien.de, kokon-architektur.de, saale-immobilien.de, jena-makler.de, architekturbuero-drewniok.de, imak-immobilien.de, vista-immobilien.de, immobilienvogel.de, aplusarchitektur.com, schwelme.de, huebl-partner.com, ar-immobilien.at.

Diese 40 Firmen nicht noch einmal anschreiben.

Hinweis: Das Gmail-Werkzeug wandelt jeden Link in einen google.com/url-Umleitungslink um (Empfänger sehen eine Weiterleitungsseite, ein Klick mehr). Abhilfe: eigene Domain mit eigenem Versandweg.

## Antworten und Rückläufer (Stand 14.11.2026)

- Hoschka Immobilien: Inhaberin geht zum Jahresende in den Ruhestand. Freundlich geantwortet, erledigt.
- Architektur Hildebrand: kein Interesse.
- Immobilienverwaltung Graf: Kritik am ersten Entwurf (zu sehr Makler, kein Trackrecord, keine Objekte). Entwurf /graf/ am 13.11. überarbeitet (Verwaltung, Bilanz, Objekte, Verwalterwechsel), Antwort gesendet, wartet auf Fotos, Videos und Kennzahlen.
- Rückläufer (Strato-Spamfilter, „No SPAM please! (B-SCORE)“): twiehaus.de, dragon24.de, housemaster24.de.

## Eigene Website „Allrich Webdesign“ (pausiert, Stand 14.11.2026)

Entwurf liegt in `allrich/` (online unter /Website/allrich/, noindex, nirgends verlinkt). Peter will sie erst später fertigstellen.
- Name: Allrich Webdesign. Zielgruppe: alle Branchen. Preis auf der Seite: „ab 990 €“. Kein Foto.
- Impressum: Peter Allrich, 14476 Potsdam, E-Mail peter.allrich1@gmail.com. Es fehlen noch Straße und Hausnummer. Keine Steuernummer, kein Gewerbe erwähnen.
- Offen: „wir“ oder „ich“, Domain allrich-webdesign.de (Peter kauft sie selbst), danach Weiterleitung per Cloudflare und Versand per Brevo mit eigener Domain, damit Links nicht über google.com/url laufen.
- Hinweis an Peter: Vor dem ersten bezahlten Auftrag die Gewerbeanmeldung klären.

## Stand 15.11.2026
- **Eigene Domain:** `allrich-webdesign.com` (gekauft bei INWX, DNS über Cloudflare, Nameserver hans/nucum.ns.cloudflare.com, A-Records auf GitHub Pages, `www` als CNAME). `CNAME`-Datei im Repo-Root. Alte Links `peterallrich1-dotcom.github.io/Website/...` leiten automatisch weiter. Neue Links ab jetzt: `https://allrich-webdesign.com/<slug>/`.
- **Startseite** `index.html` im Root ist eine Kopie von `allrich/index.html` mit angepassten Pfaden. Bei Änderungen an `allrich/index.html` die Root-Kopie neu erzeugen (Pfade `fonts/`, `film/`, `img-*`, `impressum.html`, `datenschutz.html` mit `allrich/` davor, `../` entfernen).
- **Hero-Film** `allrich/film/` aus Peters Video (dunkles Büro, New-York-Skyline). `film/screen.json` enthält pro Bild die Ecken des Monitors; darauf wird per Homografie eine saubere Seite ohne Text gelegt. Kein Foto auf der Seite (Peter will das nicht).
- **Impressum:** Peter Allrich, Am Föhrenhang 65, 14476 Potsdam (Neu Fahrland).
- **Kaya (YK Architektur, Kornwestheim):** heißer Lead, antwortete am 15.11. (Preis 990 € ok, Website stand wegen Rücken-OPs 2019–2024 still). Antwort am 15.11. abends gesendet: Link zu allrich-webdesign.com, Bitte um Visualisierungen, Fotos, Videos und Text. Nicht nachhaken, auf sein Material warten.
- **Gewerbe:** Anmeldung über eMeldung Potsdam scheiterte an der Straßenauswahl (Am Föhrenhang nicht auswählbar). Peter ruft Montag beim Gewerbeamt an (0331 289-1690).

## Live geschaltet 16.11.2026
- noindex auf der Startseite entfernt (Peter zufrieden). Titel „Peter Allrich · Webdesign Potsdam · Websites mit Scroll-Film“, Canonical, Open-Graph-Bild `allrich/og-image.jpg`, Favicon, strukturierte Daten (ProfessionalService + Person), `robots.txt`, `sitemap.xml`.
- Kundenentwürfe und Velaro bleiben noindex.
- Erledigt 16.11.: Google Search Console (Domain-Property bestätigt über Cloudflare), Sitemap eingereicht, Indexierung beantragt.
- Erledigt 16.11.: Bing Webmaster Tools (Import aus Search Console, Sitemap eingereicht). Google-Unternehmensprofil „Allrich Webdesign“ angelegt (Dienstleistungsunternehmen, Kategorie Webdesigner, Adresse verborgen, Mo–Sa 8–19 Uhr, 9 Leistungen, Beschreibung); Google prüft die Verifizierung (bis 5 Tage). Logo und Fotos ggf. noch hochladen.

## Täglicher Versand ab 16.11.2026 (Ablauf für jeden Durchgang)
**Takt (ab 17.11.2026, Peters Wunsch):** Montag bis Samstag 40 Mails pro Tag zwischen 8:30 und 12:00 Uhr Berlin, 4 Durchgänge à 10 (8:33, 9:33, 10:33, 11:33). Jeder Durchgang ist bis spätestens 12:00 fertig. Peter nicht fragen, selbstständig arbeiten (er vertraut darauf); nur echte Antworten von Firmen an ihn melden.
**STOPP seit 18.11.2026, 08:39 Uhr Berlin:** Brevo hat das Konto zur Prüfung gesperrt („E-Mail-Aktivitäten, die möglicherweise nicht unserer Anti-Spam-Richtlinie entsprechen“, Versand pausiert). D1 vom 18.11. ist noch zugestellt worden (alle 10 „delivered“). Bis Peter etwas anderes sagt: **keine Mails senden**, auch nicht über Gmail. Jeder Durchgang prüft nur Antworten und Rückläufer und meldet sie.
**Diese README hat Vorrang** vor dem Text der geplanten Aufgaben (dort steht teils noch der alte Stand: Gmail-Versand, Link nur auf die Startseite).
**Vor jedem Durchgang zuerst prüfen:** https://allrich-webdesign.com/ und https://allrich-webdesign.com/velaro/ laden mit HTTP 200 (Titel „Peter Allrich · Webdesign Potsdam …“ bzw. Velaro). Wenn nicht: nichts senden, Peter Bescheid geben.

**Vor jedem Durchgang**
1. Gmail prüfen: neue Antworten im Posteingang und Rückläufer (mailer-daemon, „Undelivered“, „Unzustellbar“). Antworten und Rückläufer hier in der Lead-Liste vermerken. Auf echte Antworten nicht selbst antworten, sondern Peter Bescheid geben (Ausnahme: nichts).
2. Lead-Liste und Gmail als Sperrliste (Gmail „Gesendet“ für Mails bis 16.11. mittags, ab dann die BCC-Kopien: Suche `from:peter@allrich-webdesign.com`): keine Firma, keine Domain, keine Person doppelt.

**Firmensuche (10 pro Durchgang)**
- Branchen: Immobilienmakler, Hausverwaltungen, Architekten. Gebiet: ganz Deutschland und Österreich, Städte rotieren (keine Stadt, die schon dran war, bevor alle anderen dran waren).
- Quellen: Gelbe Seiten `/branchen/{rubrik}/{stadt}` (Website base64 in `data-webseiteLink`), Herold `/gelbe-seiten/{stadt}/{rubrik}/` (`data-ht-label` `send_mail` / `go_to_website`). Skripte liegen in `demos/akquise/tools/`.
- **Seit 17.11. (Peter: ja):** auch Firmen mit mittelmäßiger Website (veraltet, aber mobil lesbar) anschreiben; in der Mail dann nur auf die Firma eingehen, nicht auf die Website. Architekten und Österreich stärker einbeziehen (scan.sh mit Rubrik architekten).
- **Bevorzugt Firmen mit schlechter Website** (veraltete Optik, nicht für Handy, kein https, Objekte nur als Liste, Baukasten-Look, kaum Bilder), sonst ohne Website (dann Mail aus dem Branchenbuch). Gute, moderne Websites überspringen.
- Inhabergeführt, keine Ketten/Franchise, höchstens 2 Firmen pro Stadt.
- Startseite und Impressum lesen: Vorname und Nachname der Inhaberin/des Inhabers bzw. Geschäftsführung, ein konkretes Objekt, Projekt oder Schwerpunkt für den ersten Satz.

**Versandweg ab 16.11.2026 nachmittags: Brevo** (nicht mehr das Gmail-Werkzeug, das jeden Link auf google.com/url umschreibt)
- Absender `Peter Allrich <peter@allrich-webdesign.com>`, Reply-To und BCC `peter.allrich1@gmail.com` (Antworten landen in Gmail).
- Senden: HTML der Mail in eine Datei schreiben, dann `python3 demos/akquise/tools/brevo_send.py EMPFAENGER "Vorname Nachname" "Betreff" mail.html`. Der API-Schlüssel wird vom Proxy für `api.brevo.com` eingesetzt (Platzhalter `proxy-injected`).
- Domain bei Brevo authentifiziert (Brevo-Code, DKIM brevo1/brevo2, DMARC in Cloudflare). Gratis-Tarif: 300 Mails/Tag. Test am 16.11.: Link führt ohne Zwischenseite direkt auf allrich-webdesign.com.
- Nach dem Senden die BCC-Kopien in Gmail aufräumen: Label „Akquise gesendet“ (Label_5) setzen, INBOX und UNREAD entfernen (Suche `from:peter@allrich-webdesign.com in:inbox`). Antworten der Firmen kommen trotzdem wieder in den Posteingang.
- Falls Brevo nicht erreichbar ist: nicht über Gmail ausweichen, sondern Peter Bescheid geben.

**Mail** (HTML)
- Betreff: `Eine Website-Idee für {Firma}`
- `Guten Tag {Vorname} {Nachname},`
- Erster Satz: konkret zu einem Objekt, Projekt oder Schwerpunkt der Firma (geprüft, nichts erfinden). Kritik an der Website nur, wenn geprüft und sachlich.
- `So sieht eine meiner Beispiel-Websites aus:` + Link **Hier klicken und das Beispiel ansehen** → `https://allrich-webdesign.com/velaro/` (die Villa-Seite Velaro; Velaro nie als Kunden bezeichnen)
- `Welche Bilder, Videos und Texte zu sehen sind, entscheiden allein Sie, zum Beispiel …` (passend zur Firma)
- `Ich würde mich freuen, wenn Ihnen das Beispiel gefällt.`
- `Peter Allrich`
- Darunter: `Meine Website: ` + Link `allrich-webdesign.com` → `https://allrich-webdesign.com` (geändert am 16.11.2026 auf Peters Wunsch)
- Verboten: Preis, „ausgedacht“, Velaro als Kunde, Anrufen, „melden Sie sich“.

**Nach dem Durchgang:** Jede Firma als Zeile unten eintragen (Firma | Ort | Website | Befund | gesendet am), committen und pushen.

### Versandliste ab 16.11.2026
| Firma | Ort | Website | Befund | Gesendet |
|---|---|---|---|---|
| Immobilienservice Grimm (Steffen Grimm) | Erfurt | grimm24.de | kein https, kaum Inhalt | 16.11. D1 |
| Blümel & Rohde Immobilien-Service (Olaf Blümel) | Magdeburg | bluemel-rohde.de (kontakt@bris-verwaltung.de) | „Website im Aufbau“, kein https | 16.11. D1 |
| Thomas Hund Immobilien | Magdeburg | thomas-hund-immobilien.de | alter T-Online-Baukasten, nicht mobil | 16.11. D1 |
| HMC Immobilien (Michael Homberger) | Kassel | hmci.eu (info@hmci.de) | IONOS-Baukasten, kein https | 16.11. D1 |
| Lingelbach & Choukair Immobilien (Ayse Lingelbach) | Kassel | lingelbach-choukair-immobilien.de (info@luc-immo.de) | kein https, wenig Inhalt | 16.11. D1 |
| D-RENT Immobilien (Dirk Drischmann) | Chemnitz | d-rent.de | Tabellen-Layout, kein https, nicht mobil | 16.11. D1 |
| RSI Ronald Stopp Immobilien | Chemnitz | stoppimmo.de | kein https | 16.11. D1 |
| Windisch Immobilien (Anke Windisch-Zaremba) | Oldenburg | windisch-immo.de | veraltetes Layout | 16.11. D1 |
| Kai Arnold Immobilien | Oldenburg | kai-arnold.de | älteres Tabellen-Layout | 16.11. D1 |

| Wöhrl Immobilienservice (Dr. Martin Wöhrl) | Augsburg | woehrl-immobilien.de | nicht mobil, Tabellen-Layout | 16.11. D2 |
| Immobilien-Treuhand G. Michalsky (Stephan Lonzer) | Osnabrück | immobilien-treuhand.de | eine Seite, nicht mobil | 16.11. D2 |
| Gudrun KAPITZA Immobilien | Osnabrück | kapitza-immobilien.de | Jimdo-Baukasten | 16.11. D2 |
| Kleiber Haus (Norbert Kleiber) | Bielefeld | kleiber-haus.de (hausverwaltung@) | Joomla 2012, kein https | 16.11. D2 |
| Hausverwaltung Neuhaus / AMI (Sonja Neuhaus) | Göttingen | neuhaus-verwaltung-immobilien.de (HVN@) | Tabelle, nicht mobil | 16.11. D2 |
| H + G Göttingen (Anette Wittorf) | Göttingen | hug-goe.de (hv@) | Startseite nicht mobil | 16.11. D2 |
| Immobilien Mersinger (Gerti Mersinger) | Trier | immobilien-mersinger.de | „Homepage im Aufbau“ | 16.11. D2 |
| TRIDOMUS Immobilien (Anna Modestova-Lehnertz) | Trier | tridomus.de | „TESTSEITE“, nicht mobil | 16.11. D2 |
| Nicknig Immobilien (Hans-Uwe Nicknig) | Koblenz | nicknig.com (nicknigimm@aol.com) | „Time for a new Look“ | 16.11. D2 |
| Willam & Dr. Bechtloff Immobilien (Dr. Dagmar Bechtloff) | Celle | willam-bechtloff.de (info@w-b.immobilien) | kein https, nicht mobil | 16.11. D3 |
| Lehmann-Immobilienservice (Andrea Lehmann) | Goslar | lehmann-immobilienservice.de | WebSite-X5-Baukasten | 16.11. D3 |
| Torsten Geßner Immobilien | Zwickau | gessner-immobilien.de | kein https, nicht mobil | 16.11. D3 |
| Immobilien Scott (Thomas Scott) | Plauen | immobilien-scott.de | nicht mobil | 16.11. D3 |
| Schneider Immobilien Consulting (Uwe Schneider) | Gera | schneider-immobilien-consulting.de (u.schneider-immobilien@t-online.de) | Startseite ohne Objekte | 16.11. D3 |
| Singer Immobilien (Bert Singer) | Weimar | singer-immobilien.de (mail@) | Seite von 2005, nicht mobil | 16.11. D3 |
| SNM Immobilien & Hausverwaltung (Swantje Noé) | Troistedt/Weimar | snm-immobilien.de | kein https, nicht mobil | 16.11. D3 |
| Eilenriede Immobilien (Horst Prigge) | Hannover | eilenriede-immo.de | „Browserversion veraltet“-Hinweis | 16.11. D3 |
| Immobilien Brinkmann (Monica Brinkmann) | Bremen | immo-brinkmann.de | kein https | 16.11. D3 |
| Immobilien & Hausverwaltung C. Goller (Thomas Klein) | Plauen | immobilien-goller.de | nicht mobil | 16.11. D3 (Abwesenheitsnotiz bis 19.11.) |
| Schmeißer Immobilien (Jürgen Schmeißer) | Ebsdorfergrund/Marburg | schmeisser.eu | kein https, nicht mobil | 16.11. D4 |
| SHG Hausverwaltung (Norbert Stern) | Marburg | shg-hausverwaltung.com (stern@) | WebSite-X5, 2016 | 16.11. D4 |
| Yildiz Immobilien Plus (Zeynep Yildiz) | Wetzlar | yildizimmobilienplus.de | „Seite in Bearbeitung“ | 16.11. D4 |
| HVD Hausverwaltung Dessau (Mario Saalmann) | Dessau-Roßlau | hv-dessau.de (info@) | NetObjects, nicht mobil | 16.11. D4 |
| Maklerunternehmen Thomas Fiedler | Brandenburg a. d. H. | fiedler-maklerunternehmen.de (thomas@) | eine Textseite, kein https | 17.11. D1 |
| HGV Haus- und Grundstücksverwaltung (Stefan Koch) | Rathenow | hgv-rathenow.de (0173-7182538@web.de) | „Browserversion veraltet“ | 17.11. D1 |
| bios-consult Immobilien (Uwe Rosenkranz) | Bernau | bios-consult.de | kein https, nicht mobil | 17.11. D1 |
| Family Haus Immobilien (Wilfried Sell) | Frankfurt (Oder) | family-haus-immobilien.de | nicht mobil | 17.11. D1 |
| Eismann Hausverwaltung (Marina Brem) | Heidenau | eismann-hausverwaltung.de | nur Name und Mail | 17.11. D1 |
| Harald Braunheim Immobilien | Lüdenscheid | harald-braunheim.de (post@) | nur Name, Mail, Telefon | 17.11. D1 |
| Atlant Immobilien (Steffen Zimmermann) | Nordhausen | atlant-immo.de (atlant-immo-ndh@web.de) | nicht mobil | 17.11. D2 |
| Wahry Immobilien und Hausverwaltung (Mario Wahry) | Quedlinburg | wahry-dachdecker.de (wahry-immobilien@t-online.de) | nur Dachdecker-Seite, kein https | 17.11. D2 |
| Bendix Immobilien (Frank Bendix) | Gotha | bendix-immobilien.de | TYPO3 4.5, nicht mobil | 17.11. D2 |
| HWV Haus- und Wohnungsverwaltung (Frank Eichler) | Döbeln/Zeithain | hwv.de | nicht mobil | 17.11. D3 |
| Immobilien Finanzservice Appel (Siegmund Appel) | Grimma | appel-makler.de | nicht mobil | 17.11. D3 |
| reitmayr architekten (DI Peter Reitmayr) | Graz (AT) | reitmayr-architekten.at | Startseite leer, kein https | 17.11. D4 |
| Dr. Rudolf Galler Immobilientreuhand | Graz (AT) | dr-galler.at (immo@) | Objekte nur mit JavaScript | 17.11. D4 |
| Architekt Johannes Haberl | Pöls (AT) | architekt-haberl.at (arch-haberl@aon.at) | Website 2012, kein https | 17.11. D4 |
| Immobilien Lafenthaler (Gerhard Lafenthaler) | Bad Hofgastein (AT) | lafenthaler.com (info@) | nicht mobil | 17.11. D4 |
| architekturbuehne (Elfrid Wimmer-Repp) | Salzburg (AT) | architekturbuehne.at | kein https, nicht mobil | 17.11. D4 |
| LC4 architektur (W. Lankmayer) | Salzburg (AT) | lc4.at (office@) | nicht mobil | 17.11. D4 |
| Architekturbüro Karin Ritter | Görlitz | architekturbuero-ritter.de (ab.ritter@web.de) | FrontPage 4.0, nicht mobil | 18.11. D1 |
| AVV-Immobilien (Bernd Elechnowitsch) | Pforzheim | avv-immobilien.de (avv-immobilien@live.de) | kein https, Tabellen-Layout, nicht mobil | 18.11. D1 |
| Leuprecht Bauarchitektur (Ing. Gerold Leuprecht) | Dornbirn (AT) | bauarchitektur.at (g.leuprecht@) | TYPO3 2013, kein https, nicht mobil | 18.11. D1 |
| Beyer-Schubert Architektur (Matthias Beyer-Schubert) | Eisenach | beyer-schubert.de (mail@) | „Inhalte werden überarbeitet“ | 18.11. D1 |
| Büro 4 (Jan Krahmer) | Detmold | buero4.info (post@) | Adobe GoLive, nicht mobil | 18.11. D1 |
| Becker Immobilien (Gabriele Becker) | Detmold | immobilien-becker.de (info@) | nicht mobil | 18.11. D1 |
| HELLE Architekten (Silvia und Rolf Helle) | Paderborn | helle-architektur.de (hellearchitekten@gmx.de) | kein https, nicht mobil | 18.11. D1 |
| Hausverwaltung Dieckmann (Andreas Dieckmann) | Lage | hausverwaltung-dieckmann.de (info@) | nur eine Zeile | 18.11. D1 |
| Immobilien Wolff GmbH (Detlef Wolff) | Paderborn | immobilien-wolff.com (mail@) | nicht mobil, nur kleine Vorschaubilder | 18.11. D1 |
| zottele . mallin architekten (DI Christian Zottele) | Bludenz (AT) | zottele-mallin.com (office@) | nur Kontaktdaten, nicht mobil | 18.11. D1 |
Geprüft 18.11. D1, nicht angeschrieben: beaufort.at (kein Name, keine Mail), vontrottzusolz.de (kein Impressum, nur Bilder), bachmann-nothwang.de (nur Verweis auf Kammer), makler-arnold.de (Versicherungsmakler), mrw-architekten.de (Seite ok), klauswanko.at (nur JavaScript), dazu Sachverständige/Fremdbranchen aus Eisenach, Suhl, Ilmenau, Landshut. Städte D1: Görlitz, Pforzheim, Dornbirn, Eisenach, Detmold, Paderborn, Lage, Bludenz. Noch offen für später: grossmann-architekten.de, helms-architektur.de, architektur-kraus.com (Pforzheim-Umgebung), hagelgans-architektur.de, bauplanung-tegethoff.de, kornhardt.de (Minden), iv-schwabe.de.
Geprüft 17.11. D4, nicht angeschrieben: musker.at, hofstaetter-kletzenbauer.at (kein Impressum), sixl-zt.com, zt-schatz.at (3. in Graz, für später), immobilienaust.com, immobilien-rueck.at (kein Name). Österreich über tools/scan_at.sh (Herold nach Bundesland) bringt deutlich mehr Treffer.
Geprüft 17.11. D3, ohne Treffer: Güstrow, Parchim, Ludwigslust, Waren, Torgau, Oschatz, Annaberg, Mittweida, Glauchau; eurocaptura.de (kein Impressum), prosalus-immobilien.de.
Geprüft 17.11. D2, nicht angeschrieben: geyerimmobilien.de (keine Mail, „wird neu aufgebaut“), bauwert.info (kein Name), der-vermieter.info (keine Mail), grasemann-immobilien.de (Domain zu verkaufen), dazu Bayern/Franken (Hof, Bayreuth, Kulmbach, Coburg, Ansbach, Schweinfurt, Bad Kissingen, Aschaffenburg) ohne Treffer.
Hinweis 17.11.: check.py/imp.py lesen jetzt auch gzip-Antworten (vorher Fehlalarme „KEIN-viewport“ bei modernen Seiten). Geprüft 17.11. D1, nicht angeschrieben: schedler-immobilien.de, immobilien-w-wittstock.de, fws-hausverwaltung.de, bj-hausverwaltung.de (Fehlalarm, Seiten ok), styn.immobilien (kein Name), annenhoefe-brb.de (Gewerbeobjekt), am-sonnenufer.de (Seniorenwohnen), streibel-immobilien.de (keine Mail), wortmann-immobilienverwaltung.de (Einkaufszentrum), andreasgrewe.de (Privatvermieter), immo-cux.de, zarnack.de (ok). Städte: Brandenburg a. d. H., Rathenow, Bernau, Frankfurt (Oder), Heidenau, Lüdenscheid.
| Dittrich Immobilien (Hans-Jürgen Dittrich) | Bamberg | dittrichimmobilien.de (immobilien.dittrich@arcor.de) | WebSite X5, ©2015 | 16.11. D5 Brevo |
| Lotz Immobilien (Wolfgang Oetinger) | Bamberg | lotz-immobilien.de (lotz.immobilien@web.de) | Jimdo, nicht mobil | 16.11. D5 Brevo |
| Immobilien Donhauser (Karin Donhauser) | Amberg | immobiliendonhauser.de (info@) | web to date 2014, kein https, nicht mobil | 16.11. D5 Brevo |
| Immobilien Schloßberg GmbH (Gerda Mair) | Stephanskirchen/Rosenheim | immobilien-schlossberg.de (info@) | „Stand: 12.09.2007“ | 16.11. D5 Brevo |
| Schöner Wohnen Martin Walter Immobilien GmbH (Martin Walter) | Offenburg | schoenerwohnen-immo.de (info@) | Tabellen-Layout, nicht mobil | 16.11. D5 Brevo |
| Draxler Freie Architekten (Andrea und Markus Draxler) | Hirschberg | draxler-architekten.de (info@) | IONOS-Baukasten, Titel „Homepage-Titel“ | 16.11. D5 Brevo |
| Lorenz Immobilien (Matthias Lorenz) | Neuwied | lorenzimmobilien.com (info@) | Joomla 1.5, ©2011, nicht mobil | 16.11. D5 Brevo |
| Stein Immobilien (Tina Kindler) | Neuwied | hausverwaltung-neuwied.de (TinaKindler@arcor.de) | nicht mobil | 16.11. D5 Brevo |
Hinweis D5 (16.11. nachmittags, erstmals über Brevo, neue Vorlage mit Velaro-Link und „Meine Website“): Tagessumme 40. Geprüft, nicht angeschrieben: hausverwaltung-rinne.de (schon am 13.11. angeschrieben, mr@rinne-emv.de), img-daub.de (widerspricht Werbung im Impressum), hausverwaltung-strehler.de, hausverwaltung-richter.eu, wohnraumfreunde.de, hausverwaltung-aschaffenburg.de (keine Mail), hausverwaltung-tischer.de (kein Name), alpha-immobilien-fulda.de (Platzhalter), kuhn-immo.de (Domain zu verkaufen). Städte D5: Bamberg, Amberg, Rosenheim, Offenburg, Hirschberg, Neuwied.
Hinweis 16.11.: SNM Immobilien (Swantje Noé) hat jetzt die Adresse hausverwaltung@koehler-hausservice.de (automatische Antwort). Geprüft D4, nicht angeschrieben: bj-hausverwaltung.de (defekt), consultanta.de (Platzhalter), hausverwaltung-reinarz.de, immobilienverwaltung-oezen.de, wittenbergimmobilien.de, seibel-worms.de (keine Mail), aurum-ip.de (kein Name), bepe-immobilien.de (Wartung), stegri-immobilien.de (keine Seite), immobewertung-schmidt.de (Sachverständiger). Städte D4: Marburg, Wetzlar, Dessau.
Geprüft D3, nicht angeschrieben: immobilien.if-c.biz (kein Impressum), immobilien-wolf-plauen.de (keine Mail), heimundgrund.com (kein Name), city-immobilienmakler.de (Kette), ziemek-bau.de. Städte D3: Celle, Goslar, Zwickau, Plauen, Gera, Weimar, Hannover, Bremen. Tipp: Kleinstädte liefern deutlich mehr schwache Websites (tools/scan.sh stadt1 stadt2 ...).
Geprüft, nicht angeschrieben (nicht erneut prüfen): bredereck-immobilien.de (Ltd., Impressum unklar), machalett-immobilien.de (Wartungsseite), brandhuber-immobilien.de (Strato-Platzhalter), scheunpflug.de (Domain zu verkaufen), lange-immobilien.eu (Platzhalter), thaele.de (kein Impressum), sietan.de (Sachverständiger), wentzel-immobilien.com (3. in Magdeburg). Städte 16.11. D1: Erfurt, Magdeburg, Kassel, Chemnitz, Oldenburg (je max. 2).
Geprüft D2, nicht angeschrieben: premium-hv.de / riess-und-gerle.de (Mail nur per JS), overbeck-immobilien.com (keine Website, keine Mail), kleinimmobilien.com (3. Osnabrück), zilk-immobilien.de (kein Name), auer-regensburg.de (keine Mail), krueger-kg.de (kein Impressum gefunden), drechsler-immobilien.de (3. Göttingen), objekt-raum.com, am-hv.de, wm-hausverwaltung.de (kein Name), stoelzgen.de (offline), immobilien-mueller.de (kein Name). Städte D2: Augsburg, Osnabrück, Bielefeld, Göttingen, Trier, Koblenz.

## Anrufliste ab 20.11.2026 (Peter ruft selbst an, keine Akquise-Mails mehr)
Gmail hat das Konto als Spam eingestuft, Brevo ist gesperrt. Neuer Weg: Anrufe mit Skript. Liste als Artifact: https://claude.ai/artifact/EMHDAoopE9nkAtEdRWU6c6 (privat, Status und Notizen nur lokal auf Peters Gerät).
Leads per `tools/gs_tel.py rubrik stadt` (Gelbe Seiten mit Telefonnummer). Liste 1 (Potsdam und Umgebung, gemischte Branchen): haarlack-potsdam.de, jennabella.de, physio-schulz.sutterpages.de, dobberstein-saenger.de, olafkonrad-kfzmeisterbetrieb.de, autohaus-uebermuth.de, dieautofritzen.com, malermeisterin-beuster.de, tischlerei-praetsch.de, saloncordula.de, beauty-line-kosmetikstudio.de, fotografie-aus-potsdam.de, global-art.eu, mobile-friseurin-grothe.de, gasthaus-zum-seddiner-see.de, oberdorfer-krug.de, hotel-stadt-beelitz.de, fg-malerunddesign.de, schmidtchens-haarwelt.de, gastro-bootsklause-ferch.de.
Liste 2 (ganz Deutschland ohne Potsdam/Berlin, 40 Betriebe, 20.11.2026): haarem-pirna.de, lippert-maler.de, auto-merker.com, autohaus-weis.com, cafe-im-spital.de, bisstro-alteswerk.de, bquante.de, hobein-tbs.de, haarther-keller.com, dohms-guenzel.de, malerfachbetrieb-kuehn.de, schlemmerstube.fiehring.de, gasthaus-berk.de, maler-kotte.de, mrquadrat.de, elektro-schwerin.com, elektrohinkel.de, tischlerei-bongard.de, restaurant-bernstein-hst.de, incontro-pirna.de, 1ahair.de, maler-dahlem.de, malerbetrieb-heckmann.de, holzbau-mang.de, daub-bautenschutz.de, restaurant-sommerhaus.de, megasalexandros-stendal.de, perpedes-halberstadt.de, frisoer-kaffine.de, maler-purkott.de, junge-und-junge.de, kruse-fenster.de, maler-dumke.de, pretzer-design.de, maler-grund.de, autobastian.de, hautnah-dran.de, dachdeckerei-lassen.de, britta-scherfer.de, rupp-fotografie.de.

## Kleinanzeigen ab 20.11.2026
Anzeige "Website mit Scroll-Film für Ihren Betrieb | Kostenloser Entwurf" ist online (Peter hat sie selbst eingestellt, Kategorie Weitere Dienstleistungen, 990 € Festpreis, Potsdam). 6 Bilder und Text: Kleinanzeigen-Paket (Bilder aus Startfilm und Velaro).
Branchenbücher 20.11.2026 (per Cloud-Browser eingetragen): 11880.com (kostenloser Eintrag eingereicht, Freischaltung durch 11880), Gelbe Seiten Grundeintrag (eingereicht und per Mail-Link bestätigt, Prüfung bis 3 Werktage, gilt auch für Das Örtliche/Das Telefonbuch), Hotfrog (Konto angelegt, Bestätigungsmail steht aus). Cylex blockiert Cloud-Browser. Google/Bing/Apple brauchen Login von Peter bzw. Guido.
Google-Unternehmensprofil seit 20.11. per Windsor.ai-Connector verbunden (location 7593553887613681789): Beschreibung, Website, Öffnungszeiten Mo–Sa 8–19, Logo, Titelbild, 3 Bilder, erster Beitrag gesetzt. Bilder liegen unter allrich/brand/bilder/.

Besucherstatistik: Cloudflare Web Analytics (Token auf api.cloudflare.com, nur Lesen). tools/cf_stats.py sammelt Tageswerte dauerhaft in stats/besucher.json; Dashboard https://claude.ai/artifact/PnWXZK8mygtfTQrnC9hXHX (Datensatz besucher, Datei-Upload).

## Kontaktformular (21.11.2026)

- Worker `allrich-ki` neu hochgeladen (Route `POST /kontakt`, Binding `MAIL` → peter.allrich1@gmail.com, Absender kontakt@allrich-webdesign.com).
- Test KI-Chat (`POST /`): antwortet normal.
- Test Kontaktformular (`POST /kontakt`): `{"ok":true}`, HTTP 200.
- Zieladresse peter.allrich1@gmail.com ist in Email Routing verifiziert.
- Email-Routing-Status der Zone ist mit dem API-Token nicht lesbar und nicht schaltbar (Authentication error). Weil der Versand trotzdem `ok` liefert, ist Routing sehr wahrscheinlich schon aktiv. Falls keine Test-Mail ankommt: dash.cloudflare.com → allrich-webdesign.com → Email → Email Routing → „Enable“.

## Google-Sichtbarkeit (22.11.2026)

- Neues Favicon (A mit blauem Punkt), `favicon.ico` im Root (vorher 404). Wirkt erst nach Merge in den Hauptbranch, Google übernimmt es nach Tagen bis Wochen.
- Google-Profil: Einsatzgebiet auf Potsdam, Berlin, Brandenburg verkleinert (vorher ganz DE/AT). Extras (KI-Assistent 95 €, Sprachen 149 €, Monatsbeitrag 39 €) als Leistungen ergänzt. Beitrag zum KI-Assistenten veröffentlicht.
- Bewertungslink zum Verschicken: https://search.google.com/local/writereview?placeid=ChIJRTu8ANUxfEkRzUE_MpZV_as

## Anrufliste: keine Betriebe aus Potsdam, Berlin und Umgebung (Peter, 22.11.2026)
In die Anrufliste kommen NUR Betriebe aus dem übrigen Deutschland, nie aus Potsdam, Berlin oder dem Umland (Brandenburg). Die alte Potsdam-Liste (P) ist in der Anrufliste ausgeblendet. `leads-brandenburg-22-11.csv` ist Brandenburg-Umland und wird NICHT für Anrufe genutzt.

Liste N in der Anrufliste (22.11.2026): 50 Betriebe aus 19 Städten außerhalb von Berlin/Brandenburg (Erfurt, Jena, Kiel, Bielefeld, Würzburg, Heilbronn, Fulda, Halle, Rostock, Lübeck, Münster, Regensburg, Ulm, Saarbrücken, Paderborn u. a.). Weitere 485 Treffer in `leads-deutschland-22-11.csv` (Spalte `in_liste_N` leer = noch frei).

## Später: US-Service per Cold Mail (geparkt 22.11.2026)
Peter: erst starten, wenn der deutsche Markt läuft. Plan: Zielgruppe US-Immobilienmakler (Velaro als Beispiel), Preise $1,490 / $2,490, eigene Versand-Domain + 2 Postfächer (ca. 3–15 €/Monat), 2–3 Wochen Aufwärmen, dann ca. 40 Mails/Tag, CAN-SPAM (Name, Postadresse, Abmeldung), nur öffentliche Firmenadressen. Englische Seite steht schon: allrich-webdesign.com/en/.
Aufbau (nach Peters Video, 22.11.): 2+ Zusatz-Domains (z. B. try-/get-/use-Präfix), alle per Cloudflare auf allrich-webdesign.com weitergeleitet, von der Hauptdomain nie kalt schreiben; 2–3 Postfächer pro Domain, je 20–30 Mails/Tag; 2–3 Wochen Aufwärmen. Kleiner Start ca. 40–55 €/Monat inkl. Versand-/Aufwärm-Tool. Nur USA, nicht DE/AT.

**Anrufliste (Peter, 23.11.2026):** Betriebe in der Anrufliste (Artefakt „Anrufliste Allrich“) NIE entfernen. Bei neuen Listen die alten Einträge immer drin lassen, damit Peter sieht, was mit welchem Unternehmen war (Status, Notizen, Entwurf geschickt). Vorerst keine neuen Betriebe nötig.
**Nachfassen:** Entwürfe am 23.11. verschickt an K-S Elektro (/ks-elektro/), Klaus Schmitt GmbH (/schmitt-gerbrunn/), TAFA Gartenbau (/tafa-gartenbau/), Tischlerei J.A. Neumann (/tischlerei-neumann/, starkes Interesse), YK Architektur Kaya (/yk/, neu gebaut). Peter nach 2–3 Tagen ans Nachfassen erinnern.

**Kaya (23.11.):** hat aus persönlichen Gründen vorerst abgesagt. Freundliche Antwort gesendet. NICHT nachhaken, er meldet sich selbst. Entwurf /yk/ bleibt online.

**Kaya (24.11.):** Stil gefällt ihm sehr („passt voll und ganz“), weiterhin interessiert. Meldet sich selbst, sobald es bei ihm wieder geht. NICHT nachhaken, nicht in Nachfass-Erinnerungen aufnehmen. Wenn er sich meldet: Angebot vorbereiten.

**Google-Bewertungen (23.11.):** Die 5 Bewertungen vom 22./23.11. sind von Freunden, NICHT von Kunden. Nicht auf der Website verwenden, keine Antworten dazu vorschlagen. Erst Bewertungen echter Kunden einbauen.

## Malermeister Jörn Michaelis, Neubrandenburg (24.11.2026)
Peter hat angerufen, Interesse (arbeitet gerade selbst an einer Website). Entwurf: allrich-webdesign.com/michaelis/ (Texte, Fotos und Logo von malermeister-michaelis.de, Scroll-Film aus Peters KI-Video, Vorher-Nachher-Regler mit Beispielbildern). Mail mit Entwurf am 24.11. an Malermeister-jm@web.de gesendet (über Gmail, von Peter freigegeben). Offen: echte Vorher-Nachher-Fotos, aktuelle Fotos, gewünschte E-Mail-Adresse auf der Seite, Impressum/Datenschutz.


**Haarstudio Ramazotti, Plauen (24.11.):** Marc Schröder, Tel. 03741 289 34 89, info@haarstudio-ramazotti.de. Am Telefon offen, möglicher Interessent. Entwurf /ramazotti/ gebaut (Bilder KI-generiert als Beispielbilder, so gekennzeichnet). E-Mail mit Link am 24.11. an info@haarstudio-ramazotti.de gesendet (nach Telefonat, auf Peters Anweisung). Nach 2–3 Tagen nachfassen.

**MB-Malermeister GmbH, Altheim/Wifling (24.11.):** Michael Börsch, info@mb-malermeister.de, Tel. 08703 9890315. Übergibt die Firma bald an seine Tochter, will selbst nichts mehr machen, sagte aber, Peter darf einen Entwurf schicken (für die Tochter später). Entwurf /mb-malermeister/ gebaut, ohne Fotos: Wandflächen und Techniken werden per Code gezeichnet. E-Mail mit Link am 24.11. an info@mb-malermeister.de gesendet (Hinweis: Bilder können ergänzt werden, gern an Tochter weitergeben). Nicht drängen, er meldet sich.

## Higgsfield-Videos (24.11.2026)
Higgsfield ist verbunden (Ultra-Tarif, 50 Credits waren da, jetzt aufgebraucht). Erzeugt mit Kling 3.0: zwei Drohnenflüge (je 10 s, Pro) und zwei Detail-Clips (je 5 s). Download vom Higgsfield-CDN `d8j0ntlcm91z4.cloudfront.net` ist in der Cloud-Umgebung freigegeben. Einzelbilder: 119 Frames, `film/hd/` (1920 px) und `film/sd/` (720×960 Hochformat-Ausschnitt fürs Handy).
- **/mb-malermeister/**: Scroll-Film „Drohne über Villa, Maler auf dem Gerüst, Flug ins Wohnzimmer mit grüner Wand“ statt der gezeichneten Wand, neuer Bereich „Handwerk in Bewegung“ mit Clips Rolle (Terrakotta) und Marmorputz. Alles als Beispielvideo gekennzeichnet.
- **/tischlerei-neumann/**: neuer Scroll-Film-Abschnitt nach dem Foto-Hero: Drohne fliegt in ein Holzhaus, Tischler montiert Einbauschrank, fertige Holzküche.
- **Design der Beispielseiten (Peter, 24.11. abends):** normales Allrich-Design (Fraunces + Manrope, hell/dunkel im Wechsel), Scroll-Film oben. Aus jeder bestehenden Seite das Beste: Erzählteil mit Wort-Einblendung und gleitender Karte (MB), Klickpunkte im Bild (Ramazotti), Leistungen als gleitende Karten (MB), Techniken bzw. Holzarten zum Antippen (MB/Sorger), Vorher/Nachher-Regler (TAFA/Michaelis, beim Maler per Code gezeichnet), Clips (MB), Klapptafel mit Erreichbarkeit und Live-Status (Ramazotti), „Drei Schritte“ (TAFA). Das Poppins-Design nach dem „ellis“-Video ist verworfen.
- **Beispielseiten (Peter, 24.11.: erfundene Musterbetriebe, keine echten Firmen):** /beispiel-maler/ („Farbkontor“, Maler-Drohnenflug + Clips Rolle und Marmorputz) und /beispiel-tischler/ („Werkholz“, Tischler-Drohnenflug + Clip Montage). Keine Kontaktdaten, keine Zahlen, Knopf führt zu allrich-webdesign.com. Die zuvor gebauten Entwürfe für MAL MICH (Hof) und Tischlerei Sorger (Plauen) wurden gelöscht, nichts davon wurde verschickt.

## Nachfass-Runde Montag 30.11.2026 (Peter hat alle mit Entwurf angerufen)
Preise ab jetzt (Live-Seite, im Repo noch alt): Start 990 €, Premium 1.390 € statt 1.490 € (Jahresend-Aktion bis 31.12.2026). Hosting und Pflege 49 €/Monat (monatlich kündbar) oder 490 €/Jahr (40,83 €/Monat): Hosting, Domain, SSL, bis 1 Std. Änderungen/Monat, Updates, Backups. Extras: Eigene Verwaltung (Login, Fahrzeuge/Objekte selbst pflegen) 390 € einmalig, NUR mit Jahres-Hosting 490 €/Jahr, Mindestlaufzeit 12 Monate; KI-Assistent 120 € + 10 €/Monat; Sprache 149 €; Google-Check 199 €. Peter ist Kleinunternehmer: keine Umsatzsteuer (§ 19 UStG). Zahlung nach Wahl des Kunden: 100 % bei Auftrag oder 50 % bei Auftrag, 50 % beim Livegang.

- **Limitless Performance (Emre Türkan, 0157 50987507, info@limitlessperformance.de): heißester Lead.** Findet den Entwurf /limitless/ „sehr geil“, hat ihn selbst angeschaut, wollte ein Angebot. Angebot am 30.11. per Mail und WhatsApp verschickt (Bild: Premium 1.390 €, Zahlung 100 % oder 50/50, optional Selbstverwaltung 390 € + 490 €/Jahr). Per Du. Bis Mi 02.12. nachfassen. Offen: Startet das Jahres-Hosting bei Selbstverwaltung nach den 3 Gratis-Monaten oder sofort?
- **Tischlerei J.A. Neumann (Lübeck):** hatte reingeschaut, aber nichts gefunden. Peter hat am 30.11. Entwurf /tischlerei-neumann/ + Beispielseite /holm-hain/ an info@tischlerei-jan.de geschickt, er schaut es sich an.
- **TAFA Gartenbau (Tafa Sadrijaj):** findet den Entwurf super, Preis 990 € genannt. Hat wenig Zeit, schaut in Ruhe und meldet sich. WhatsApp geschickt, nette Antwort mit Emoji. Abwarten.
- **Klaus Schmitt GmbH (Würzburg):** wieder der Vater Klaus Schmitt. Sohn entscheidet, arbeitet täglich 6:30–17 Uhr, Jahresabschluss am 11.12. Vater gibt ihm die Nummer. Nach dem 11.12. nachfassen.
- **Haarstudio Ramazotti (Marc Schröder):** nicht rangegangen, Rückruf abwarten. Sonst private Handy-/WhatsApp-Nummer raussuchen.
- **Tischlerei Lüders (Peter Walther):** nicht rangegangen, nochmal versuchen.
- **myAirplane (Sebastian Kortwich):** baut selbst, findet die Seite aber super schön. Empfiehlt Peter weiter. Abgeschlossen.
- **Malermeister Jörn Michaelis:** baut selbst, 500–1.000 € lohnen sich für ihn nicht, genug Kunden. Empfiehlt Peter weiter. Abgeschlossen.
- **K-S Elektro (Bielefeld):** 30.11. angerufen, geht nicht ran. WhatsApp vom Freitag ungelesen, keine Fotos (am 26.11. noch sehr interessiert). Mi 02.12. einmal vormittags anrufen, sonst bis nächste Woche ruhen lassen.
- **nobleunique (Markus Stempfer, Starnberg):** 26.11. und 30.11. angerufen, nie rangegangen; Instagram-DM ungelesen. Eigener Entwurf /nobleunique/ (Platzhalter-Filme). 30.11. Mail an go@nobleunique.group als Gmail-Entwurf vorbereitet (Peter schickt selbst). Danach nicht weiter drängen.
- Nicht nachhaken: YK Architektur (Kaya), MB-Malermeister (Börsch).

**E-Mail-Versand ab 30.11.2026 (Peter):** Gmail landet nur noch im Spam. Wichtige Mails schickt Peter selbst über **peter.allrich@web.de**. Mails nur noch an Leute, die am Telefon wirklich Interesse gezeigt haben, keine kalten Mails. Gmail-Entwürfe nur noch als Textvorlage nutzen.

**Vetter Architektur (Martin Ralf Vetter, Kronberg/Bad Homburg, 0176 80172987), 30.11.:** sehr gutes Interesse. Ihr Webdesigner ist in der Corona-Zeit gestorben, die Website wurde nie fertig, er sucht schon länger einen guten Webdesigner. Schaut bis Ende der Woche rein und meldet sich selbst. Sonst in 1–2 Wochen nachfassen (ca. 07.–14.12.). Will nur E-Mail, kein WhatsApp. Entwurf **/vetter/** gebaut (Ardena-Film wiederverwendet über ../ardena/film, Zeitlinie nach HOAI-Leistungsphasen, Haus erkunden, Grundriss, seine Texte, Projektfotos direkt von seiner Seite geladen). Live auf Branch claude/elegant-fermi-bsu21u (= Quelle von allrich-webdesign.com). Mail am 30.11. von web.de verschickt.

## Neue Zielgruppe ab 30.11.2026 (Peter, nach vielen Anrufen)
Handwerker (Elektriker, Maler, Tischler …), Cafés und Friseure wollen oft, haben aber kein Geld. **Ab jetzt nur noch zahlungskräftige Branchen anrufen:** Architekten (Villen), Immobilienmakler/Bauträger, Autohändler (Sportwagen, Oldtimer, Premium), Auto- und Sportwagenvermieter. Gebiet: ganz Deutschland, **ohne Potsdam** (und Umland). Kein Österreich/Schweiz.
- Anrufliste umgestellt: 27 neue Premium-Betriebe als „Neu anrufen“ (extra/1300–1326, Feld `prio: "premium"`, je mit Einstieg und passender Beispielseite: Autos → /autovermietung/, Architekten → /ardena/, Makler → /velaro/). Darunter z. B. Jungblut Sportwagen (Hamburg), CF Sportwagen (Montabaur), Kutschker Leischner Architekten (Starnberg), Wiebke Thomas (Blankenese), Aulfes-Steinmüller (Tegernsee), Uwe Gerth (Sylt), Léonard Immobilien (Düsseldorf).
- Nicht angerufene Handwerks-/Café-Einträge sowie AT/CH/IT und Potsdam (extra 1157–1162, 1166–1177) mit `fokus: false` aus „Neu anrufen“ genommen, NICHT gelöscht (Feld `aus_fokus` mit Grund). Bereits angerufene Betriebe bleiben unverändert sichtbar.
- Leads recherchiert über TinyFish (Suche + Abruf von Startseite und Impressum), weil Gelbe Seiten aus der Cloud-Umgebung gesperrt sind.
- **Pflicht vor jeder neuen Lead-Runde (Peter, 30.11.):** keine Betriebe, die schon einmal dran waren. Jede neue Firma gegen (1) alle Einträge der Anrufliste (HTML-LEADS + DB `extra`), (2) alle Domains in dieser README, (3) die CSV-Listen und (4) Gmail `in:anywhere` (to:/from: Domain) prüfen, nach Domain, Telefonnummer und Name. Runde vom 30.11. (extra/1300–1326) geprüft: keine Dopplung.
