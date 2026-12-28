"""
On-demand HTTP link auditor for README.md.
Checks every external repository and live demo URL linked in README.md.
Run manually when network access is available:
    python3 scripts/audit_links.py
"""

from __future__ import annotations
import re
import urllib.error
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"


def extract_links(markdown: str) -> list[str]:
    urls = re.findall(r'href="(https?://[^"]+)"', markdown)
    # Deduplicate while preserving order
    seen: set[str] = set()
    unique: list[str] = []
    for url in urls:
        if url not in seen:
            seen.add(url)
            unique.append(url)
    return unique


def check_url(url: str) -> tuple[str, str]:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read(8192).decode("utf-8", errors="replace")
            title_match = re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S)
            title = title_match.group(1).strip()[:60] if title_match else ""
            return str(resp.status), title
    except urllib.error.HTTPError as exc:
        return str(exc.code), exc.reason
    except Exception as exc:
        return "ERR", str(exc)


def main() -> None:
    text = README_PATH.read_text(encoding="utf-8")
    links = extract_links(text)
    print(f"Auditing {len(links)} unique external links in README.md...\n")
    failures = 0
    for url in links:
        status, info = check_url(url)
        ok = status.isdigit() and 200 <= int(status) < 400
        marker = "OK" if ok else "FAIL"
        if not ok:
            failures += 1
        suffix = f" | {info}" if info else ""
        print(f"[{marker:4}] {status:>3} | {url}{suffix}")
    print(f"\nDone. {len(links) - failures}/{len(links)} reachable.")


if __name__ == "__main__":
    main()
