# malgordon.com rebuild plan

_Drafted 14 Dec 2026. Design directions: A — The Ledger Feed, B — Launch Pad, C — The Index (Claude Design canvas)._

## Goals
- Homepage follows the 30products30days.com structure: nav → hero with stats → "now running" banner → date-grouped launch feed (newest first).
- Every product is listed on the homepage in chronological order.
- A blog with one launch post per product, plus non-launch posts.

## Site map
| Path | Purpose |
|---|---|
| `/` | Hero + stats, now-running banner, product feed (grouped by month or day), latest posts, work-with-me CTA |
| `/products/` | Full product archive with category filters (Game, Tool, Simulator, Website…) and status (live / building / retired) |
| `/products/<slug>/` | Product page: screenshot, what it is, stack, launch date, link to the launch post, link to the live site |
| `/blog/` | All posts, filterable by tag: Launch, Build notes, Marketing |
| `/blog/<slug>/` | Post page; launch posts link back to their product page |
| `/about/` | Bio and the existing career ledger (moved off the homepage) |
| `/work-with-me/` | Services and the existing budget-filtered project brief form |
| `/contact/` | Short general contact form (Turnstile kept) |
| `/now/` | Optional: what I am building this month |
| `/malspace/` | Kept as is (easter egg, linked from footer) |
| `/feed.xml` | RSS for blog posts and launches |

## Content model
- One source of truth: `data/products.json` (slug, name, number, launch date, categories, status, url, image, one-line description, launch-post slug).
- Blog posts as Markdown files in `content/blog/` with front matter (title, date, tags, product slug if a launch post).
- A Python build script (extends the existing `scripts/`) generates the homepage feed, product pages, blog pages, `sitemap.xml` and `feed.xml`. Hosting stays as is (static).

## Migration
1. Export the 26 homepage cards and the 34 `projects/*.html` pages into `products.json`; decide on the 8 pages not on the homepage (adshirts, blingvaders, buildcloud, charttv, sleepcap, threadster, malspace, tareeq).
2. Write or backfill a launch post for each product (short format: what, why, how, link).
3. Keep old URLs working: redirect `projects/<name>.html` → `/products/<slug>/` and `/current-projects/` → `/products/`.
4. Carry over analytics events, OG/meta injection, Turnstile and the theme toggle.

## Open decisions
- Design direction (A, B or C).
- Feed grouping: by month (A, C) or by day (B).
- Which unlisted products to include, and whether "building" products appear in the feed.
