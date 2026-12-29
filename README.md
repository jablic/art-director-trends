# Art Director: CG & Visual Trends Intelligence

An **auto-updating** AI Agent Skill (`SKILL.md`) that keeps your Art Director agent aligned with the latest trends in **visual art, computer graphics (CG), real-time rendering, and AI art direction**.

## How Auto-Updating Works
This repository includes a **GitHub Actions workflow** (`.github/workflows/update-trends.yml`) that runs every week (and on manual trigger) to execute `scripts/fetch_trends.py`. It fetches fresh RSS/Atom updates from leading CG and design sources and commits them to `trends/FEED_DIGEST.md`.

## Installation
Clone or copy into your agent's skills directory:
- **Antigravity:** `~/.gemini/config/skills/art-director-trends/SKILL.md`
- **Claude Code / Cursor:** `.claude/skills/art-director-trends/SKILL.md`

## Repository Contents
- `SKILL.md` — Core Trend-Aware Art Director skill
- `trends/LATEST_TRENDS.md` — Synthesized 2025–2026 macro-trends (SIGGRAPH, Behance, ArtStation)
- `trends/FEED_DIGEST.md` — Auto-updated feed digest
- `scripts/fetch_trends.py` — Zero-dependency Python RSS/Atom aggregator
- `.github/workflows/update-trends.yml` — Weekly automated updater
