#!/usr/bin/env python3
"""
Zero-cost AI video model release radar.

Checks official RSS/Atom feeds defined in automation/sources.json for
video-generation model announcements. Compares against automation/seen_models.json
and emits newly detected items as JSON (and optionally Markdown for GitHub Issues).

Uses only the Python standard library so it runs fast and free in GitHub Actions.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SOURCES_PATH = BASE_DIR / "sources.json"
SEEN_PATH = BASE_DIR / "seen_models.json"
USER_AGENT = "filmmaking-skills-model-radar/0.1 (+https://github.com/frankhoubre/filmmaking-skills)"


def fetch_feed(url: str, timeout: int = 15) -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"[warn] Could not fetch {url}: {exc}", file=sys.stderr)
        return None


def parse_entries(xml_bytes: bytes) -> list[dict[str, str]]:
    entries: list[dict[str, str]] = []
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        print(f"[warn] Failed to parse XML: {exc}", file=sys.stderr)
        return entries

    # Support RSS <item> and Atom <entry>
    for elem in root.iter():
        tag = elem.tag.split("}")[-1].lower()
        if tag not in {"item", "entry"}:
            continue

        title = ""
        link = ""
        summary = ""
        published = ""

        for child in elem:
            ctag = child.tag.split("}")[-1].lower()
            text = (child.text or "").strip()
            if ctag == "title" and not title:
                title = text
            elif ctag == "link" and not link:
                link = text or child.attrib.get("href", "").strip()
            elif ctag in {"description", "summary", "content"} and not summary:
                summary = text[:500]
            elif ctag in {"pubdate", "published", "updated"} and not published:
                published = text

        if title and link:
            entries.append(
                {
                    "title": title,
                    "link": link,
                    "summary": summary,
                    "published": published,
                }
            )
    return entries


def matches_keywords(entry: dict[str, str], keywords: list[str]) -> list[str]:
    haystack = f"{entry['title']} {entry['summary']}".lower()
    return [kw for kw in keywords if kw.lower() in haystack]


def format_markdown(hits: list[dict[str, object]]) -> str:
    lines = [
        "## New AI Video Model Signal(s) Detected",
        "",
        "Review the signal(s) below. Only create a new skill if this is a **major model release** (not a minor patch).",
        "",
    ]
    for hit in hits:
        kws = ", ".join(hit["matched_keywords"])  # type: ignore[arg-type]
        lines.append(f"### [{hit['title']}]({hit['link']})")
        lines.append(f"- **Source**: {hit['source']}")
        if hit.get("published"):
            lines.append(f"- **Published**: {hit['published']}")
        lines.append(f"- **Matched keywords**: `{kws}`")
        lines.append("")
    lines.extend(
        [
            "---",
            "### Next Step (Draft Skill via Claude Code / Antigravity)",
            "If this release deserves a dedicated skill, run your agent with `automation/new-model-skill-prompt.md` + `knowledge/frank-directing-dna.md` to generate:",
            "1. A draft `plugin/skills/<model>-director/SKILL.md` rooted in Frank's directing rules",
            "2. The **3-shot directorial stress-test protocol** (dynamic angle, close-up emotion, spatial continuity)",
            "3. Draft launch hooks for YouTube / X / LinkedIn",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check AI video model feeds for major new releases.")
    parser.add_argument("--update-seen", action="store_true", help="Record newly detected URLs in seen_models.json")
    parser.add_argument("--markdown-out", type=Path, help="Optional file path to write Markdown report if hits exist")
    args = parser.parse_args()

    sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    seen_data = json.loads(SEEN_PATH.read_text(encoding="utf-8"))
    seen_urls = set(seen_data.get("seen_urls", []))
    keywords: list[str] = sources.get("keywords", [])

    hits: list[dict[str, object]] = []

    for feed in sources.get("feeds", []):
        xml_bytes = fetch_feed(feed["url"])
        if not xml_bytes:
            continue
        for entry in parse_entries(xml_bytes):
            if entry["link"] in seen_urls:
                continue
            matched = matches_keywords(entry, keywords)
            if matched:
                hits.append(
                    {
                        "source": feed["name"],
                        "title": entry["title"],
                        "link": entry["link"],
                        "published": entry["published"],
                        "matched_keywords": matched,
                    }
                )
                seen_urls.add(entry["link"])

    if args.update_seen and hits:
        SEEN_PATH.write_text(
            json.dumps({"seen_urls": sorted(seen_urls)}, indent=2) + "\n",
            encoding="utf-8",
        )

    if hits and args.markdown_out:
        args.markdown_out.write_text(format_markdown(hits) + "\n", encoding="utf-8")

    print(json.dumps({"count": len(hits), "hits": hits}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
