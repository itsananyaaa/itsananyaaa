"""
Self-contained 3D isometric GitHub contribution skyline updater.
Fetches the live contribution calendar via GitHub GraphQL API using
GITHUB_TOKEN (or GH_TOKEN), updates scripts/manifest.json, and regenerates
assets/activity/skyline_3d.svg with dynamic month labels and streaks.

Falls back cleanly to the committed scripts/manifest.json if no token is set.
"""

from __future__ import annotations
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

from design_tokens import (
    COLOR_BG, COLOR_CARD, COLOR_BORDER, COLOR_RED_HOT, COLOR_RED_ACCENT,
    COLOR_WHITE, COLOR_GREY_MUTED, FONT_ANTON, FONT_INTER
)
from svg_engine import text_path

LOGIN = os.environ.get("GITHUB_PROFILE_LOGIN", "itsananyaaa")
MANIFEST_PATH = SCRIPT_DIR / "manifest.json"
SKYLINE_PATH = REPO_ROOT / "assets" / "activity" / "skyline_3d.svg"

FONT_URLS = {
    "Anton-Regular.ttf": "https://github.com/google/fonts/raw/main/ofl/anton/Anton-Regular.ttf",
    "Inter-Bold.ttf": "https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf",
}

MONTH_ABBR = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def resolve_fonts() -> tuple[str, str]:
    """Use local fonts when available; otherwise download OFL fonts to /tmp for CI."""
    if Path(FONT_ANTON).exists() and Path(FONT_INTER).exists():
        return FONT_ANTON, FONT_INTER

    cache_dir = Path("/tmp/skyline_fonts")
    cache_dir.mkdir(parents=True, exist_ok=True)
    resolved: dict[str, str] = {}
    for fname, url in FONT_URLS.items():
        dest = cache_dir / fname
        if not dest.exists():
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                dest.write_bytes(resp.read())
        resolved[fname] = str(dest)
    return resolved["Anton-Regular.ttf"], resolved["Inter-Bold.ttf"]


def fetch_contributions_graphql(login: str, token: str) -> dict:
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": login}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "itsananyaaa-skyline-updater",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def compute_streaks(days: list[dict]) -> tuple[int, int]:
    """Compute (current_streak, longest_streak) from chronological daily entries."""
    longest = 0
    run = 0
    for d in days:
        if d["count"] > 0:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 0

    # Current streak: allow today (last entry) to be 0 if yesterday had a commit
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["count"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["count"] > 0:
        current += 1
        idx -= 1
    return current, longest


def load_or_update_manifest() -> dict:
    manifest: dict = {}
    if MANIFEST_PATH.exists():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        print(f"Fetching live contribution calendar for @{LOGIN} via GraphQL...")
        cal = fetch_contributions_graphql(LOGIN, token)
        days = [
            {"date": day["date"], "count": int(day["contributionCount"])}
            for week in cal["weeks"]
            for day in week["contributionDays"]
        ]
        total = int(cal["totalContributions"])
        current_streak, longest_streak = compute_streaks(days)
        now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

        manifest["login"] = LOGIN
        manifest["fetched_at"] = now_iso
        manifest["window"] = {"from": days[0]["date"], "to": days[-1]["date"]}
        manifest["contributions"] = total
        manifest["current_streak_days"] = current_streak
        manifest["longest_streak_days"] = longest_streak
        manifest["days"] = days
        MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"Updated manifest.json: {total} contributions, streak {current_streak}d (longest {longest_streak}d)")
    else:
        print("No GITHUB_TOKEN/GH_TOKEN found; using existing scripts/manifest.json snapshot.")
    return manifest


def fmt_month_year(date_str: str) -> str:
    d = dt.date.fromisoformat(date_str)
    return f"{MONTH_ABBR[d.month - 1]} {d.year}"


def render_skyline(manifest: dict) -> None:
    font_anton, font_inter = resolve_fonts()

    w, h = 1000, 395
    days = manifest["days"]
    total_contributions = manifest["contributions"]
    current_streak = manifest["current_streak_days"]
    longest_streak = manifest["longest_streak_days"]
    win_from = fmt_month_year(manifest["window"]["from"])
    win_to = fmt_month_year(manifest["window"]["to"])

    header = f"""
    {text_path(font_inter, "07 // GITHUB LIVING RECORD", 50, 38, 11, fill=COLOR_RED_HOT, tracking=0.15)}
    {text_path(font_anton, "AUTHENTIC 3D CONTRIBUTION SKYLINE", 50, 75, 32, fill=COLOR_WHITE, tracking=0.03)}
    {text_path(font_inter, f"{total_contributions} CONTRIBUTIONS ({win_from} - {win_to}) // AUTO-UPDATED", 50, 99, 10, fill=COLOR_GREY_MUTED, tracking=0.09)}

    <g transform="translate(680, 20)">
      <rect class="card-hover" x="0" y="0" width="270" height="74" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
      {text_path(font_inter, "CURRENT STREAK", 20, 25, 9, fill=COLOR_GREY_MUTED, tracking=0.15)}
      {text_path(font_anton, f"{current_streak} DAYS", 20, 56, 26, fill=COLOR_RED_HOT, tracking=0.03)}
      {text_path(font_inter, f"LONGEST: {longest_streak} DAYS", 130, 53, 10, fill=COLOR_WHITE, tracking=0.1)}
    </g>
    """

    # Group chronological days into 7-day columns (keep last 52–53 weeks)
    weeks_count = (len(days) + 6) // 7
    x_start = 75
    col_w = 845.0 / max(weeks_count - 1, 1)
    tile_w = 7.2
    tile_h = 3.6
    max_count = max((d["count"] for d in days), default=1)

    pillars: list[tuple[int, str]] = []
    month_markers: list[tuple[str, float]] = []
    last_month: int | None = None

    for week_idx in range(weeks_count):
        base_x = x_start + week_idx * col_w
        first_idx = week_idx * 7
        if first_idx < len(days):
            d_obj = dt.date.fromisoformat(days[first_idx]["date"])
            if d_obj.month != last_month:
                lbl = f"{MONTH_ABBR[d_obj.month - 1]} '{str(d_obj.year)[2:]}" if (last_month is None or d_obj.month == 1) else MONTH_ABBR[d_obj.month - 1]
                month_markers.append((lbl, base_x))
                last_month = d_obj.month

        for day_idx in range(7):
            idx = week_idx * 7 + day_idx
            if idx >= len(days):
                continue
            count = days[idx]["count"]

            cx = base_x - (day_idx - 3) * 4.4
            cy = 248 + (day_idx - 3) * 7.8

            if count == 0:
                ht = 3
                top_col, side_col, side_col_r = "#151518", "#0D0D0F", "#08080A"
            else:
                ratio = count / max_count
                ht = 10 + ratio * 66
                if count <= 2:
                    top_col, side_col, side_col_r = "#720000", "#450204", "#300102"
                elif count <= 5:
                    top_col, side_col, side_col_r = COLOR_RED_ACCENT, "#650508", "#480305"
                elif count <= 10:
                    top_col, side_col, side_col_r = COLOR_RED_HOT, COLOR_RED_ACCENT, "#650508"
                else:
                    top_col, side_col, side_col_r = "#FF525D", COLOR_RED_HOT, COLOR_RED_ACCENT

            top_p = f"{cx:.1f},{cy - tile_h - ht:.1f} {cx + tile_w:.1f},{cy - ht:.1f} {cx:.1f},{cy + tile_h - ht:.1f} {cx - tile_w:.1f},{cy - ht:.1f}"
            left_p = f"{cx - tile_w:.1f},{cy - ht:.1f} {cx:.1f},{cy + tile_h - ht:.1f} {cx:.1f},{cy + tile_h:.1f} {cx - tile_w:.1f},{cy:.1f}"
            right_p = f"{cx + tile_w:.1f},{cy - ht:.1f} {cx:.1f},{cy + tile_h - ht:.1f} {cx:.1f},{cy + tile_h:.1f} {cx + tile_w:.1f},{cy:.1f}"

            polygon_xml = (
                f'<polygon points="{left_p}" fill="{side_col}"/>'
                f'<polygon points="{right_p}" fill="{side_col_r}"/>'
                f'<polygon points="{top_p}" fill="{top_col}" stroke="{COLOR_BG}" stroke-width="0.45"/>'
            )
            pillars.append((day_idx * 100 + week_idx, polygon_xml))

    pillars.sort(key=lambda p: p[0])
    rendered_pillars = "\n".join(p[1] for p in pillars)

    # Filter crowded edge labels so consecutive labels always have >= 42px spacing
    filtered_months: list[tuple[str, float]] = []
    for lbl, mx in month_markers:
        if not filtered_months or (mx - filtered_months[-1][1]) >= 42:
            filtered_months.append((lbl, mx))

    months_xml = ""
    for lbl, mx in filtered_months:
        months_xml += f"""
        <line x1="{mx:.1f}" y1="316" x2="{mx:.1f}" y2="324" stroke="{COLOR_BORDER}" stroke-width="1"/>
        {text_path(font_inter, lbl, mx, 344, 9, fill=COLOR_GREY_MUTED, anchor="middle", tracking=0.1)}
        """

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%">
  <defs>
    <style>
      @media (prefers-reduced-motion: reduce) {{ .animated {{ animation: none !important; }} }}
      .card-hover {{ transition: stroke 0.25s ease, filter 0.25s ease; }}
      .card-hover:hover {{ stroke: {COLOR_RED_HOT} !important; stroke-width: 1.5px !important; }}
    </style>
  </defs>
  <rect width="100%" height="100%" fill="{COLOR_BG}"/>
  {header}
  <g>
    {rendered_pillars}
  </g>
  <line x1="60" y1="316" x2="940" y2="316" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
  {months_xml}
</svg>"""

    SKYLINE_PATH.parent.mkdir(parents=True, exist_ok=True)
    SKYLINE_PATH.write_text(svg, encoding="utf-8")
    print(f"Generated {SKYLINE_PATH.relative_to(REPO_ROOT)} ({SKYLINE_PATH.stat().st_size / 1024:.1f} KB)")


def main() -> None:
    manifest = load_or_update_manifest()
    render_skyline(manifest)


if __name__ == "__main__":
    main()
