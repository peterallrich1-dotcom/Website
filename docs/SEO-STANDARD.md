# SEO-Standard (verbindlich für Next.js-Projekte in diesem Repo)

> Strikter technischer Standard. Gilt für jede neue Seite und jede neue Next.js-App in diesem Repository.
> Kurzregeln für Agents stehen in [`CLAUDE.md`](../CLAUDE.md). Bei Widerspruch gilt dieses Dokument.
> Werte wie Site-Name, Autor (`s0vers`), GitHub-Link und Beispiel-Locales stammen aus dem Starter-Template
> (`s0vers/next-app-i18n-starter`) und sind **Platzhalter**, die pro Projekt ersetzt werden müssen.

---

The full reference for how this starter builds search metadata. The agent skills in `.agents/skills/nextjs-seo-*` (if present) cover deeper practice: indexing faults, hreflang, structured data, commerce, content, measurement, and AI search.

The SEO setup uses the Next.js Metadata API, next-intl URL helpers, JSON-LD structured data, and generated sitemap and robots routes. Canonical and alternate URLs follow `localePrefix: "as-needed"` routing.

## SEO architecture overview

```
┌─────────────────────────────────────────────────────────────────┐
│  src/lib/site.ts                                                │
│  siteConfig.url and author                                      │
└──────────────────────────┬──────────────────────────────────────┘
                           │
         ┌─────────────────┼─────────────────┐
         ▼                 ▼                 ▼
  layout.tsx          page.tsx          sitemap.ts / robots.ts
  generateMetadata    JSON-LD           crawl directives
  (head tags)         (structured data)
         │
         ▼
  dictionary/{locale}.json → Metadata namespace (translated title and description)
         │
         ▼
  getPathname({ locale, href })  ←  correct URLs per locale (as-needed)
```

## Files involved

| File                          | SEO responsibility                                                      |
| ----------------------------- | ----------------------------------------------------------------------- |
| `src/lib/site.ts`             | Site name, canonical base URL, author info, URL helpers                 |
| `src/i18n/locales.ts`         | Locale settings, including fonts and Open Graph locale tags             |
| `src/app/[locale]/layout.tsx` | `generateMetadata` builds `<head>` metadata for each locale             |
| `src/app/[locale]/page.tsx`   | Root homepage `WebSite` JSON-LD and localized launch guide              |
| `src/app/sitemap.ts`          | `/sitemap.xml` with hreflang language alternates                        |
| `src/app/robots.ts`           | `/robots.txt` with sitemap reference                                    |
| `dictionary/{locale}.json`    | Locale-specific `Metadata.title` and `Metadata.description`             |
| `public/og-image.png`         | Social sharing preview image (1200×630)                                 |
| `public/llms.txt`             | Machine-readable project reference                                      |

## Central site config

Shared site identity and the URL used by SEO helpers live in `src/lib/site.ts`:

```ts
export const siteConfig = {
  name: "Next.js 16 i18n Starter",
  url: getSiteOrigin(), // local default: http://localhost:3000; production requires NEXT_PUBLIC_SITE_URL
  github: "https://github.com/s0vers/next-app-i18n-starter",
  author: {
    name: "Sovers Tonmoy Pandey",
    alias: "s0vers",
    url: "https://s0vers.com/",
    twitter: "@s0ver5",
    github: "https://github.com/s0vers",
  },
  googleSiteVerification: process.env.GOOGLE_SITE_VERIFICATION,
} as const;
```

In local development, the URL defaults to `http://localhost:3000`. Production builds require `NEXT_PUBLIC_SITE_URL` to be a valid HTTPS origin with no path, query, or fragment; the build rejects local and common example domains. Also replace the site identity and author details in this file and translate metadata in `dictionary/*.json`. Set `GOOGLE_SITE_VERIFICATION` only when you have a token for the deployed domain.

## Metadata API (`generateMetadata`)

`src/lib/site.ts` exports `createLocalizedMetadata`, which is used by the locale layout and should be reused by page-level routes. It centralizes canonical URLs, reciprocal language alternates, Open Graph, Twitter, robots, and optional verification fields.

```ts
export async function generateMetadata({ params }): Promise<Metadata> {
  const { locale } = await params;
  if (!hasLocale(routing.locales, locale)) notFound();
  const t = await getTranslations({ locale, namespace: "Metadata" });
  return createLocalizedMetadata({
    locale,
    title: t("title"),
    description: t("description"),
    pathname: "/",
  });
}
```

## Metadata fields in HTML

| Metadata field         | Rendered output                         | Purpose                                            |
| ---------------------- | --------------------------------------- | -------------------------------------------------- |
| `metadataBase`         | Base for resolving relative URLs        | Makes `/og-image.png` resolve to full absolute URL |
| `title`                | `<title>`                               | Browser tab + search result headline               |
| `description`          | `<meta name="description">`             | Search snippet text                                |
| `authors`              | `<meta name="author">`                  | Content author attribution                         |
| `creator`              | `<meta name="creator">`                 | Creator handle                                     |
| `applicationName`      | `<meta name="application-name">`        | PWA / app identity                                 |
| `alternates.canonical` | `<link rel="canonical">`                | Preferred URL for this locale's page               |
| `alternates.languages` | `<link rel="alternate" hreflang="...">` | Tells Google about all language versions           |
| `openGraph.*`          | `<meta property="og:...">`              | Facebook, LinkedIn, Discord, iMessage previews     |
| `twitter.*`            | `<meta name="twitter:...">`             | Twitter/X card previews                            |
| `robots`               | `<meta name="robots">`                  | Crawl/index directives for all bots                |
| `robots.googleBot`     | `<meta name="googlebot">`               | Google-specific preview snippet settings           |

## Locale-aware URLs and hreflang

The helper `getLocaleUrl` in `src/lib/site.ts` builds correct absolute URLs using next-intl's `getPathname`:

```ts
function getLocaleUrl(locale: AppLocale, href = "/") {
  const pathname = getPathname({ locale, href });
  return new URL(pathname, siteConfig.url).toString();
}
```

Because routing uses `localePrefix: "as-needed"`, paths differ per locale (example set):

| Route locale | `lang` / `hreflang` | `getPathname` result | Full canonical URL (example) |
| ------------ | ------------------- | -------------------- | ---------------------------- |
| `en`         | `en-US`             | `/`                  | `https://your-domain.com/`   |
| `ar`         | `ar-SA`             | `/ar`                | `https://your-domain.com/ar` |
| `zh`         | `zh-Hans-CN`        | `/zh`                | `https://your-domain.com/zh` |
| `es`         | `es-ES`             | `/es`                | `https://your-domain.com/es` |
| `ja`         | `ja-JP`             | `/ja`                | `https://your-domain.com/ja` |

`getPathname` keeps URLs aligned with the routing policy. The default locale has no prefix with `as-needed`. Use it for canonical, hreflang, and sitemap URLs.

`alternates.languages` produces hreflang tags like:

```html
<link rel="alternate" hreflang="en-US" href="https://your-domain.com/" />
<link rel="alternate" hreflang="ar-SA" href="https://your-domain.com/ar" />
<link rel="alternate" hreflang="zh-Hans-CN" href="https://your-domain.com/zh" />
<link rel="alternate" hreflang="es-ES" href="https://your-domain.com/es" />
<link rel="alternate" hreflang="ja-JP" href="https://your-domain.com/ja" />
```

Each locale's page includes hreflang links pointing to **all** language versions, including itself.

## Translation-driven metadata

Page titles and descriptions come from the `Metadata` namespace in each dictionary file. **No `keywords` field** — Google ignores the meta-keywords tag.

```json
// dictionary/en.json
"Metadata": {
  "title": "…",
  "description": "…"
}
```

Every locale has translated `Metadata` blocks. To update SEO copy: edit the `Metadata` namespace in every `dictionary/{locale}.json`, then rebuild.

## HTML semantics (`lang` and `dir`)

```tsx
<html
  lang={localeConfig[locale].languageTag} // e.g. "ar-SA", "zh-Hans-CN"
  dir={localeConfig[locale].dir}          // "rtl" or "ltr", set per locale in locales.ts
  className={initialTheme}
>
```

`localeConfig` maps route keys to BCP 47 language tags and Open Graph locale tags. `dir` comes from the same registry, so a new right-to-left locale needs one field, not a code change. Search engines primarily determine page language from visible content, so translate the page itself as well as its metadata.

```ts
export function generateStaticParams() {
  return routing.locales.map((locale) => ({ locale }));
}
```

## JSON-LD structured data

The default-locale homepage (`/`) emits **exactly one** server-rendered `WebSite` JSON-LD node. Other locale homepages do not emit a domain-level site-name node, and no author identity is asserted in structured data unless verified. This follows Google's [site-name requirements](https://developers.google.com/search/docs/appearance/site-names) and the [Next.js JSON-LD guidance](https://nextjs.org/docs/app/guides/json-ld).

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "…",
  "alternateName": "…",
  "url": "https://your-domain.com/",
  "inLanguage": "en"
}
```

The serialization helper escapes `<` (e.g. `JSON.stringify(data).replace(/</g, "\\u003c")`) before embedding JSON in an HTML script element. Validate with [Schema Markup Validator](https://validator.schema.org/). Site-name markup is not supported by the Rich Results Test; verify with Search Console URL Inspection.

Page-type schema (e.g. `LocalBusiness`, `Restaurant`, `Product`, `Article`, `BreadcrumbList`) is added per page only when it matches visible page content.

## Sitemap

`src/app/sitemap.ts` generates `/sitemap.xml` from the configured locales.

```ts
export default function sitemap(): MetadataRoute.Sitemap {
  const languages = getAlternateLanguages();

  return routing.locales.map((locale) => ({
    url: getLocaleUrl(locale),
    alternates: { languages },
  }));
}
```

Each localized URL has its own sitemap entry, and every entry lists all language variants, including itself and an `x-default` fallback ([Google's localized sitemap guidance](https://developers.google.com/search/docs/specialty/international/localized-versions#sitemap)). **No synthetic `lastModified`**; add one only with a verified content update date.

```xml
<url>
  <loc>https://your-domain.com/</loc>
  <xhtml:link rel="alternate" hreflang="en-US" href="https://your-domain.com/" />
  <xhtml:link rel="alternate" hreflang="ar-SA" href="https://your-domain.com/ar" />
  <xhtml:link rel="alternate" hreflang="x-default" href="https://your-domain.com/" />
</url>
```

When you add pages beyond the home page, extend `sitemap.ts` with an entry for every localized URL, each with the same `getAlternateLanguages("/your-page")` map.

## Robots.txt

```ts
export default function robots(): MetadataRoute.Robots {
  return {
    rules: { userAgent: "*", allow: "/" },
    sitemap: `${siteConfig.url}/sitemap.xml`,
  };
}
```

The sitemap URL uses `siteConfig.url` so it stays correct across environments.

## Open Graph and Twitter Cards

| Property          | Value source                                         |
| ----------------- | ---------------------------------------------------- |
| `og:title`        | `dictionary/{locale}.json` → `Metadata.title`        |
| `og:description`  | `dictionary/{locale}.json` → `Metadata.description`  |
| `og:url`          | Locale-specific canonical URL                        |
| `og:site_name`    | `siteConfig.name`                                    |
| `og:locale`       | Locale tag from `localeConfig` (e.g. `de_DE`)        |
| `og:type`         | `website`                                            |
| `og:image`        | `/og-image.png` → resolved via `metadataBase`        |
| `og:image:width`  | `1200`                                               |
| `og:image:height` | `630`                                                |
| `og:image:alt`    | Localized title                                      |

| Twitter property      | Value                    |
| --------------------- | ------------------------ |
| `twitter:card`        | `summary_large_image`    |
| `twitter:title`       | Localized title          |
| `twitter:description` | Localized description    |
| `twitter:image`       | `/og-image.png`          |
| `twitter:creator`     | `siteConfig.author.twitter` |

`public/og-image.png`: 1200×630 px (1.91:1), site name/branding, important content centered.

## Google Search Console verification

Optional, server-only env var `GOOGLE_SITE_VERIFICATION`; never commit the token.

```ts
verification: siteConfig.googleSiteVerification
  ? { google: siteConfig.googleSiteVerification }
  : undefined,
```

## AI search and crawler access

Put useful content in server-rendered HTML, use descriptive headings and internal links, and check crawler access in `robots.txt`, hosting rules, and CDN configuration. Google does not require special AI schema; `llms.txt` is not a Google ranking signal (optional only). Search crawlers and training crawlers are separate (`OAI-SearchBot` vs `GPTBot`, `Claude-SearchBot` vs `ClaudeBot`, `PerplexityBot` vs user fetcher) — choose a policy explicitly per project, after checking each provider's current docs: [OpenAI](https://developers.openai.com/api/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers).

`localeDetection` stays **disabled**: `/` never redirects based on cookie or `Accept-Language`. Each locale has a directly crawlable, self-canonical URL; visitors switch language via a visible switcher.

Measurement: verify domain and sitemap in [Google Search Console](https://search.google.com/search-console) and [Bing Webmaster Tools](https://www.bing.com/webmasters). None of this guarantees indexing, rankings, or AI citations.

## Adding SEO to a new page

For a page at `src/app/[locale]/about/page.tsx`:

### Page-level metadata

```tsx
import { hasLocale } from "next-intl";
import { notFound } from "next/navigation";
import { getTranslations } from "next-intl/server";
import { routing } from "@/i18n/routing";
import { createLocalizedMetadata } from "@/lib/site";
import type { Metadata } from "next";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}): Promise<Metadata> {
  const { locale } = await params;
  if (!hasLocale(routing.locales, locale)) notFound();
  const t = await getTranslations({ locale, namespace: "About" });

  return createLocalizedMetadata({
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
    pathname: "/about",
  });
}
```

### Sitemap entries

```ts
const languages = getAlternateLanguages("/about");
const aboutEntries = routing.locales.map((locale) => ({
  url: getLocaleUrl(locale, "/about"),
  alternates: { languages },
}));
```

Add `metaTitle` and `metaDescription` keys to the `About` namespace in **all** dictionary files.

## Production SEO checklist

- [ ] Set `NEXT_PUBLIC_SITE_URL` to your production domain (HTTPS origin, no path/query/fragment)
- [ ] Replace the demo site name, repository link, and author details in `src/lib/site.ts`
- [ ] Replace `public/og-image.png` with your branded 1200×630 image
- [ ] Set `GOOGLE_SITE_VERIFICATION` if using meta-tag verification
- [ ] Run the launch gate (`.agents/skills/nextjs-seo-technical/references/audits-launches-migrations.md#launch-gate`, if present) and confirm origin, identity, and page copy
- [ ] Translate `Metadata` namespace in all dictionary files
- [ ] Submit `https://your-domain.com/sitemap.xml` in Google Search Console
- [ ] Verify hreflang with [hreflang Tags Testing Tool](https://technicalseo.com/tools/hreflang/)
- [ ] Validate JSON-LD with [Schema Markup Validator](https://validator.schema.org/); check site-name eligibility with Search Console URL Inspection
- [ ] Test social previews with [opengraph.xyz](https://www.opengraph.xyz/)
- [ ] Confirm `/robots.txt` and `/sitemap.xml` return 200 in production
- [ ] Add new pages to `sitemap.ts` with locale alternates
- [ ] Confirm the language and region targets in `src/i18n/locales.ts` match real audience and market research

## Verifying SEO output

```bash
bun run dev   # or npm run dev
curl -s http://localhost:3000 | grep -E '<title>|<meta|<link rel="canonical"|<link rel="alternate"'
curl -s http://localhost:3000/ar | grep '<html'      # lang + dir
curl http://localhost:3000/sitemap.xml
curl http://localhost:3000/robots.txt
curl -s http://localhost:3000 | grep -c 'application/ld+json'   # default homepage: exactly 1 WebSite node
```
