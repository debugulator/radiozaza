"""Build the Radio Za-Za site.

Reads src/data.json plus the page templates in src/, and writes the finished site to _site/.
Run from the repo root:  python3 scripts/build.py

To change a song, edit src/data.json and push. GitHub Actions runs this script and publishes _site/.
"""
import json
import re
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "src", ROOT / "_site"

# Which template becomes which page. The first entry is the homepage.
PAGES = {
    "index.html": "pause.template.html",
    "classic/index.html": "classic.template.html",
}
STATIC = ["CNAME", ".nojekyll"]           # copied from the repo root
ASSETS = ROOT / "assets"                   # copied to the site root as-is

SPOTIFY_ID = re.compile(r"^[0-9A-Za-z]{22}$")


def load_and_check():
    d = json.loads((SRC / "data.json").read_text(encoding="utf-8"))
    names = [s["name"] for s in d["stations"]]
    problems = []
    if len(set(names)) != len(names):
        problems.append("duplicate station names")
    ids = Counter(t["id"] for t in d["tracks"])
    problems += [f"track id {i} is used {n} times" for i, n in ids.items() if n > 1]
    for t in d["tracks"]:
        if t["s"] not in names:
            problems.append(f"track {t['id']} ({t['t']}) has unknown station {t['s']!r}")
        if not t.get("a") or not t.get("t"):
            problems.append(f"track {t['id']} is missing an artist or title")
        if "sp" in t and not SPOTIFY_ID.match(t["sp"]):
            problems.append(f"track {t['id']} ({t['t']}) has a malformed Spotify id {t['sp']!r}")
    if problems:
        raise SystemExit("data.json has problems:\n  " + "\n  ".join(problems))
    # Station counts are always recomputed, so they can never drift from the tracklist.
    per = Counter(t["s"] for t in d["tracks"])
    for s in d["stations"]:
        s["count"] = per[s["name"]]
    return d


def main():
    d = load_and_check()
    data = {k: d[k] for k in ("stations", "tracks", "version", "updated")}
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for page, tpl in PAGES.items():
        html = (SRC / tpl).read_text(encoding="utf-8")
        assert html.count("/*DATA*/") == 1, f"{tpl} needs exactly one /*DATA*/ marker"
        dest = OUT / page
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html.replace("/*DATA*/", js), encoding="utf-8")
    for name in STATIC:
        if (ROOT / name).exists():
            shutil.copy(ROOT / name, OUT / name)
    for f in ASSETS.glob("*"):
        if f.is_file():
            shutil.copy(f, OUT / f.name)

    linked = sum(1 for t in d["tracks"] if t.get("sp"))
    print(f"{d['version']}: {len(d['tracks'])} songs, {len(d['stations'])} stations, "
          f"{linked} linked on Spotify. Built {', '.join(PAGES)}.")


if __name__ == "__main__":
    main()
