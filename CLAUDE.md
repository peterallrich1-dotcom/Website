# Projektregeln

## SEO-Standard (verbindlich)

Für jede Next.js-App und jede neue Seite in diesem Repo gilt [`docs/SEO-STANDARD.md`](docs/SEO-STANDARD.md) als strikter technischer Standard. Wende ihn automatisch an, ohne dass danach gefragt wird.

### Bei jeder neuen Seite (`src/app/[locale]/**/page.tsx`)
1. `generateMetadata` mit `hasLocale`-Guard + `notFound()`, Texte via `getTranslations`, Rückgabe **immer** über `createLocalizedMetadata({ locale, title, description, pathname })` aus `src/lib/site.ts`. Keine handgeschriebenen `canonical`/`alternates`/`openGraph`-Objekte.
2. `metaTitle` + `metaDescription` im Namespace der Seite in **allen** `dictionary/{locale}.json` anlegen (übersetzt, kein Platzhalter). Kein `keywords`-Feld.
3. `src/app/sitemap.ts` erweitern: ein Eintrag pro Locale via `getLocaleUrl(locale, pathname)`, jeder mit `alternates.languages = getAlternateLanguages(pathname)` (inkl. Selbstreferenz + `x-default`). Kein erfundenes `lastModified`.
4. JSON-LD nur, wenn es sichtbaren Inhalt beschreibt; serverseitig rendern, `<` escapen. `WebSite`-Knoten **nur** auf der Default-Locale-Startseite `/`, genau einmal.
5. URLs ausschließlich über next-intl `getPathname` bauen (`localePrefix: "as-needed"`); keine hartkodierten Locale-Präfixe oder Domains — Basis ist `siteConfig.url`.

### Feste Grundregeln
- `NEXT_PUBLIC_SITE_URL` muss in Produktion ein HTTPS-Origin ohne Pfad/Query/Fragment sein; der Build lehnt localhost/Beispiel-Domains ab.
- `<html lang={languageTag} dir={dir}>` aus `localeConfig`; `localeDetection` bleibt deaktiviert.
- `robots.ts` verweist auf `${siteConfig.url}/sitemap.xml`; KI-Crawler-Politik pro Projekt bewusst festlegen.
- `GOOGLE_SITE_VERIFICATION` nur als Env-Secret, nie committen.
- OG-Bild `public/og-image.png` 1200×630; Twitter-Card `summary_large_image`.
- Starter-Identität (`s0vers`, „Next.js 16 i18n Starter“) ist Platzhalter und muss vor Launch ersetzt sein.

### Prüfung auf Anfrage
Wenn um eine SEO-Prüfung gebeten wird: Code gegen jeden Punkt der „Production SEO checklist“ und der Regeln oben prüfen, Ergebnis als Tabelle **erfüllt / nicht erfüllt / nicht prüfbar (nur live/extern)** mit Datei:Zeile ausgeben, dann wenn möglich Build starten und die curl-Befehle aus „Verifying SEO output“ ausführen.

### Geltungsbereich
Die bestehenden Demos unter `demos/` sind statisches HTML, kein Next.js. Für sie gelten die Prinzipien sinngemäß (Title, Description, Canonical, OG/Twitter, `lang`, passendes JSON-LD), nicht die Next.js-Dateistruktur.
