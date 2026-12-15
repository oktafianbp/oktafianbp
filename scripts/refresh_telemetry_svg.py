"""Generates self-hosted Light & Dark SVG telemetry summary cards for oktafianbp/oktafianbp."""

import datetime as dt
import os
import urllib.request
import json
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(BASE, "assets")


def fetch_public_stats() -> dict:
    try:
        req = urllib.request.Request(
            "https://api.github.com/users/oktafianbp/repos?per_page=100",
            headers={"User-Agent": "oktafianbp-profile-ci", "Accept": "application/vnd.github+json"},
        )
        with urllib.request.urlopen(req, timeout=15) as r:
            repos = json.loads(r.read().decode("utf-8"))
        pub_count = sum(1 for x in repos if not x.get("private") and x.get("name") != "cover-letter-studio")
        stars = sum(int(x.get("stargazers_count", 0)) for x in repos if x.get("name") != "cover-letter-studio")
        return {"repos": pub_count, "stars": stars}
    except Exception:
        return {"repos": 10, "stars": 0}


def build_card(stats: dict, theme: str) -> str:
    dark = theme == "dark"
    bg = "#061412" if dark else "#F2F7F5"
    card = "#0A2420" if dark else "#FFFFFF"
    border = "#1E4E45" if dark else "#CBD5E1"
    ink = "#F8FAFC" if dark else "#0A2420"
    muted = "#CBD5E1" if dark else "#334155"
    acc = "#34D399" if dark else "#047857"
    today = dt.date.today().isoformat()

    cards = [
        ("Public Repos", str(stats["repos"]), "GitHub + Pages + Labs"),
        ("Enterprise QA", "394 Tests", ">6,255 Assert | -85% ETag"),
        ("20 kV Utility", "347 PDKB", "18,143.197 kWh Preserved"),
        ("Edge ML / Solar", "93.34%", "87.6% Solar CAPEX Cut"),
    ]
    blocks = []
    for i, (lbl, val, sub) in enumerate(cards):
        x = 24 + i * 210
        blocks.append(
            f'<rect x="{x}" y="44" width="196" height="82" rx="8" fill="{card}" stroke="{border}" stroke-width="1.2"/>'
            f'<text x="{x + 12}" y="66" font-family="\'Plus Jakarta Sans\', \'Segoe UI\', sans-serif" font-size="11.5" font-weight="600" fill="{muted}">{lbl}</text>'
            f'<text x="{x + 12}" y="94" font-family="monospace" font-size="20" font-weight="700" fill="{acc}">{val}</text>'
            f'<text x="{x + 12}" y="114" font-family="\'Plus Jakarta Sans\', \'Segoe UI\', sans-serif" font-size="10.5" fill="{muted}">{sub}</text>'
        )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 148" width="880" height="148" role="img" aria-label="Oktafian Verified Telemetry Card">'
        f'<title>Oktafian Verified Telemetry Card ({today})</title>'
        f'<rect width="880" height="148" rx="12" fill="{bg}" stroke="{border}" stroke-width="1.5"/>'
        f'<text x="24" y="28" font-family="\'Plus Jakarta Sans\', \'Segoe UI\', sans-serif" font-size="13" font-weight="700" fill="{ink}">Verified Engineering &amp; Software Telemetry</text>'
        f'<text x="856" y="28" text-anchor="end" font-family="monospace" font-size="11" fill="{muted}">BAN-PT Unggul &amp; IABEE | TOEFL 590 CEFR B2 | Synced {today}</text>'
        f'{"".join(blocks)}'
        f'</svg>\n'
    )
    ET.fromstring(svg)
    return svg


def main() -> None:
    os.makedirs(ASSETS, exist_ok=True)
    stats = fetch_public_stats()
    for theme in ("light", "dark"):
        out = os.path.join(ASSETS, f"telemetry_card_{theme}.svg")
        with open(out, "w", encoding="utf-8") as f:
            f.write(build_card(stats, theme))
    print(f"TELEMETRY_CARDS_OK repos={stats['repos']}")


if __name__ == "__main__":
    main()
