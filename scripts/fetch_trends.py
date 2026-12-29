#!/usr/bin/env python3
"""Fetch latest RSS/Atom headlines from CG, Art, and Design sources."""

import datetime
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

FEEDS = [
    ("Blender Developers Blog", "https://code.blender.org/feed/"),
    ("Creative Bloq", "https://www.creativebloq.com/feeds/all"),
    ("CGChannel", "https://www.cgchannel.com/feed/"),
    ("It's Nice That", "https://www.itsnicethat.com/rss"),
]

OUTPUT_PATH = Path(__file__).resolve().parent.parent / "trends" / "FEED_DIGEST.md"


def fetch_feed(name: str, url: str, limit: int = 5) -> list[str]:
    req = urllib.request.Request(url, headers={"User-Agent": "art-director-trends-bot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
        root = ET.fromstring(data)
    except Exception as exc:
        return [f"- *Could not fetch {name}: {exc}*"]

    items = []
    # RSS 2.0
    for item in root.findall(".//item")[:limit]:
        title = (item.findtext("title") or "Untitled").strip()
        link = (item.findtext("link") or "").strip()
        items.append(f"- [{title}]({link})")

    # Atom fallback
    if not items:
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall(".//atom:entry", ns)[:limit]:
            title = (entry.findtext("atom:title", namespaces=ns) or "Untitled").strip()
            link_el = entry.find("atom:link", ns)
            link = link_el.attrib.get("href", "") if link_el is not None else ""
            items.append(f"- [{title}]({link})")

    return items or [f"- *No entries found for {name}*"]


def main() -> None:
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Auto-Updated CG & Art Trends Digest",
        f"*Last updated: {now}*",
        "",
    ]
    for name, url in FEEDS:
        lines.append(f"## {name}")
        lines.extend(fetch_feed(name, url))
        lines.append("")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Updated {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
