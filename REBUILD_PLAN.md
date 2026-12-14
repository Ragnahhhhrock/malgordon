# malgordon.com rebuild plan

_Drafted 14 Dec 2026. Design directions: A — The Ledger Feed, B — Launch Pad, C — The Index (design canvas)._

## Goals
- Homepage follows the 30products30days.com structure: nav → hero with stats → "now running" banner → date-grouped launch feed (newest first).
- Every product is listed on the homepage in chronological order.
- A blog with one launch post per product, plus non-launch posts.

## Site map
| Path | Purpose |
|---|---|
| `/` | Hero + stats, now-running banner, product feed (newest first, 10 per page, paginated at `/page/2/` etc.), latest posts, work-with-me CTA |
| `/products/` | Full product archive with category filters (Game, Tool, Simulator, Website…) and status (live / building / retired) |
| `/products/<slug>/` | Product page: screenshot, what it is, stack, launch date, link to the launch post, link to the live site |
| `/blog/` | All posts, filterable by tag: Launch, Build notes, Marketing |
| `/blog/<slug>/` | Post page; launch posts link back to their product page |
| `/about/` | Bio and the existing career ledger (moved off the homepage) |
| `/work-with-me/` | Services and the existing budget-filtered project brief form |
| `/contact/` | Short general contact form (Turnstile kept) |
| `/now/` | Optional: what I am building this month |
| `/malspace/` | Kept as is, linked from the header nav (as now) and the footer |
| `/feed.xml` | RSS for blog posts and launches |

## Page-load animations (match 30products30days.com)
- Headline words rise in one by one (0.55s each, 110ms stagger); intro line fades in after.
- Hero stat tiles pop in (0.5s, 150ms stagger); the product counter counts up and bumps when it lands.
- Feed rows: icon pops and title slides in, staggered 90ms per row (triggered as rows scroll into view).
- Pill buttons lift on hover.
- All motion is off when the visitor sets prefers-reduced-motion.

## Content model
- One source of truth: `data/products.json` (slug, name, number, launch date, categories, url, image, one-line description, launch-post slug, 30P30D day if any).
- Categories match 30products30days.com exactly: Games, Puzzles, Christmas, Video, Photos, Creative tools, Productivity, Education, Health, Finance, Writing, Music, Social, Community, AI, Web, Physical, Service, Mobile first. A product can have several. Products launched on 30P30D use their 30P30D tags.
- A product listed on both sites appears once, under its earliest launch date.
- Blog posts as Markdown files in `content/blog/` with front matter (title, date, tags, product slug if a launch post).
- A Python build script (extends the existing `scripts/`) generates the homepage feed, product pages, blog pages, `sitemap.xml` and `feed.xml`. Hosting stays as is (static).

## Launch
- The rebuild launches on 30 Products 30 Days: add the "Part of 30 Products 30 Days" badge (`assets/logos/30p30d-launch-badge.svg`, linking to https://30products30days.com) to the site footer and the homepage OG image, and publish one launch post on the challenge site.

## Migration
1. Export the 26 homepage cards and the 34 `projects/*.html` pages into `products.json`; decide on the 8 pages not on the homepage (adshirts, blingvaders, buildcloud, charttv, sleepcap, threadster, malspace, tareeq).
2. Write or backfill a launch post for each product (short format: what, why, how, link).
3. Keep old URLs working: redirect `projects/<name>.html` → `/products/<slug>/` and `/current-projects/` → `/products/`.
4. Carry over analytics events, OG/meta injection, Turnstile and the theme toggle.

## Open decisions
- Design direction (A, B or C).
- Feed grouping: by month (A, C) or by day (B).
- Which unlisted products to include (all listed products are live).
