# Fresher Jobs Feed

A small Python job feed for freshers, plus a mobile-first web page that shows it.
Built for the Beep engineering hiring task (**frontend track**).

**Live demo:** https://job-feed-starter-azure.vercel.app
**Try a deep link:** https://job-feed-starter-azure.vercel.app/?city=Pune&q=analyst

---

## What it does

`data/jobs.json` holds 325 fictional job posts. The Python package cleans them into a
fresher-only feed (176 posts), and a single static page lets you browse that feed.

**The page**
- City filter in a bottom sheet, with live counts that follow your search
- Search on role or company (every word you type has to match)
- Newest first, with a "New" badge on the most recent posts
- Filters live in the URL (`?city=Pune&q=analyst`), so any view can be shared or bookmarked
- Floating, centred, frosted-glass bottom nav: Jobs, Search, Cities, Theme
- Light and dark themes (follows your system, the Theme button overrides it and remembers the choice)
- Mobile-first layout that becomes two columns on larger screens
- Plain HTML, CSS and JavaScript. No framework, no build step, no dependencies

---

## The bugs I fixed

Three tests failed at the start (`pytest -q`). All fixes are in `jobfeed/feed.py`, and the tests are untouched.

| Function | What was wrong | Fix |
|---|---|---|
| `min_years` | Read the **last** number, so `"0-2 yrs"` counted as 2 and `"1-3 years"` as 3. Real freshers were dropped. | Read the **first** number. |
| `normalize_city` | Looked up aliases case-sensitively, so `"bangalore"` never became `Bengaluru`. | Lowercase and collapse spaces first, then look up the alias. |
| `dedupe` | Compared raw strings, so case and spacing differences hid duplicates. | Key on lowercased company + title + normalized city. URL tracking params (`utm_*`) are never part of the key. |
| `fresher_feed` | Deduped **before** filtering, so a non-fresher twin listed first hid the fresher post. 12 real fresher posts were lost. | Filter first, then dedupe. The feed is 176 posts instead of 164. |

The fourth bug has no failing test, so it is worth knowing about. See `NOTES.md` for the short write-up.

---

## Project structure

```
.
├── index.html          # the whole page (HTML + CSS + JS in one file)
├── feed.js             # generated data for the page: window.FEED = [...]
├── build_feed.py       # writes feed.js from fresher_feed()
├── jobfeed/
│   └── feed.py         # load, normalize_city, min_years, is_fresher, dedupe, fresher_feed
├── tests/
│   └── test_feed.py
├── data/
│   └── jobs.json       # 325 fictional posts
├── conftest.py         # lets plain `pytest -q` import the package
├── NOTES.md            # what broke, what changed, what I threw away
└── ISSUE.md            # the original task
```

---

## Run it locally

You need Python 3.9+ and nothing else for the page.

```bash
# 1. Run the tests
pip install pytest
python -m pytest -q          # expected: 3 passed

# 2. Rebuild the page data (only needed if you change the data or the cleaning code)
python build_feed.py         # expected: 176 posts written to feed.js

# 3. Open the page
#    Option A: double-click index.html
#    Option B: serve it
python -m http.server 8000   # then open http://localhost:8000
```

`index.html` reads `feed.js` through a normal `<script>` tag, so it also works straight from disk (`file://`).

---

## How the data flows

```
data/jobs.json  ->  jobfeed.feed.fresher_feed()  ->  build_feed.py  ->  feed.js  ->  index.html
```

The cleaning rules exist in exactly one place (`jobfeed/feed.py`). The page does not
re-implement them. `build_feed.py` also removes `utm_*` tracking parameters from links,
turns ALL-CAPS titles into Title Case, and sorts newest first.

---

## Design decisions

- **One cleaning path.** A second copy of the rules in JavaScript would drift from the Python one, so the page only displays what Python produced.
- **`<script>` instead of `fetch()`** for the data, because `fetch` fails when the page is opened from a local file.
- **No framework.** The page is small enough that a build step would add risk and nothing else.
- **Readability first.** Text, tags and nav labels are designed for strong contrast in both themes, and the frosted glass falls back to a solid surface where blur is unsupported or transparency is reduced.
- **Safe rendering.** Job data is written into the page with `textContent`, never `innerHTML`.

---

## Deploy

It is a static site, so it deploys from the repo root with no build command.

- **Vercel:** import the repo, set Framework to "Other", leave the build command empty.
- **GitHub Pages:** Settings, then Pages, then deploy from the `main` branch, root folder.

---

*Pehla Kadam and all job posts are fictional and made up for this task.*
