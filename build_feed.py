"""Build feed.js from data/jobs.json using jobfeed.feed."""
import json
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from jobfeed.feed import fresher_feed, load


def strip_utm(url):
    """Remove utm_* query parameters from a URL."""
    parts = urlsplit(url)
    kept = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if not k.lower().startswith("utm_")]
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(kept), parts.fragment))


def clean_title(title):
    """Collapse whitespace and convert ALL-CAPS titles to Title Case."""
    collapsed = " ".join(title.split())
    return collapsed.title() if collapsed.isupper() else collapsed


def clean_job(job):
    """Return a cleaned copy of a job dict for frontend consumption."""
    return {
        **job,
        "title": clean_title(job["title"]),
        "company": " ".join(job["company"].split()),
        "url": strip_utm(job["url"]),
    }


def main():
    jobs = fresher_feed(load())
    cleaned = [clean_job(j) for j in jobs]
    cleaned.sort(key=lambda j: (j["posted_on"], j["id"]), reverse=True)
    with open("feed.js", "w", encoding="utf-8") as f:
        f.write("window.FEED = ")
        json.dump(cleaned, f, ensure_ascii=False, indent=2)
        f.write(";\n")
    print(f"Wrote {len(cleaned)} posts to feed.js")


if __name__ == "__main__":
    main()
