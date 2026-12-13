# Demo content: design and plan

**Why:** Bhara is shown as a demo and portfolio piece. It must look like a busy Bangladeshi rental
marketplace, not an empty shell. Local database only.

## Decisions

- "Advertisements" means rental listings. No promo banners.
- Listing copy is original, in mixed English / Bangla / Banglish. Facebook Marketplace was used only
  to learn typical items, brands, wording and Taka prices. No Marketplace photos or text are copied.
- Photos come from Wikimedia Commons under free licences; credits live in
  `core/demo_data/photos.json` and are rendered to `docs/DEMO_PHOTO_CREDITS.md`.
- Re-running `seed_demo` replaces demo accounts' listings, rentals and reviews. Accounts outside the
  `017000000XX` range, and everything they own, are never touched.

## Approaches considered

1. **Extend `seed_demo` (picked):** goes through the real models and rental state machine.
2. Commit a filled SQLite file: fast, but opaque, goes stale, and dates freeze.
3. Hardcode more items in the frontend: that is the problem being removed.

## Targets

- About 150 listings, at least 12 visible in each of the 10 categories.
- 40+ users across Bangladesh; every one owns listings and has rentals as both owner and renter.
- Rentals in all six statuses, at least 120; at least 150 reviews; dates spread over past months.

## Tasks

1. `core/demo_data/listings.py`, `people.py`, `reviews.py` (static content).
2. `core/demo_data/photos.json` plus `fetch_demo_photos` command (downloads to `media/demo/`).
3. Rewrite `seed_demo` around the data; update its tests.
4. Backend: `category` filter and `/api/listings/category_counts/`, with tests.
5. Frontend: browse loads every page, similar items load, real rating, homepage uses real data.
6. Verify in the browser: home, browse, every category, item page, rentals, my listings, mobile.

## Review focus

- Seeding when a demo user has rented a non-demo listing: that rental must survive.
- Seeding without downloaded photos (fresh clone, tests): generated placeholder, no crash.
- Re-seeding must not leave orphaned image files behind.
- Homepage when the API is down or has no listings: section hides instead of showing dead cards.
- Category selected on browse: must include listings beyond the first page.
