# NOTES: Beep hiring task, frontend track
- **Broke:** `min_years` read the last number, so "0-2 yrs" became 2 and "1-3 years" became 3 and real freshers vanished. Now reads the first.
- **Broke:** `normalize_city` matched aliases case-sensitively ("bangalore" never matched). Now lowercases and collapses spaces first.
- **Broke:** `dedupe` compared raw strings. The key is now lowercased company + title + normalized city; URL tracking params never enter the key.
- **Broke:** `fresher_feed` deduped before filtering, so a senior twin listed first hid the fresher post (12 lost). Now filters, then dedupes: 176 posts.
- **Changed:** only those functions in `jobfeed/feed.py`, plus a root `conftest.py` so plain `pytest -q` finds the package. Tests untouched.
- **Built:** `index.html`, one mobile-first file, no framework: city filter with live counts, search on role/company, newest first, filters kept in the URL.
- **UI:** Material 3 tokens, light/dark themes, frosted glass with an opaque fallback, motion on transform/opacity only and switched off under reduced-motion.
- **Data:** `python build_feed.py` writes `feed.js` from `fresher_feed()`, so the page and the tests share one cleaning path.
- **Threw away:** a JS copy of the cleaning rules (two copies drift) and `fetch("feed.json")` (fails when opened from file://).
