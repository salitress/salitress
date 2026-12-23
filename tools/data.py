"""Live data for the README graphics: fetch, tidy up, remember.

Every source keeps its last good answer in tools/data/. A fetch that fails
only prints a warning and the build goes on with what it remembers, so a
network hiccup never breaks the daily run.

Set README_OFFLINE=1 to skip the network and build from the saved copies.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import re
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
OFFLINE = os.environ.get("README_OFFLINE") == "1"
AGENT = "salitress-readme/1.0"

LOGIN = "salitress"
SITE = "https://adriansalas.tech"
WRITEUPS_URL = SITE + "/writeups/"
HONEYPOT_URL = SITE + "/proyectos/honeypot/stats.json"

WEEKS = 22


def _get(url: str, body: bytes | None = None, headers: dict | None = None) -> bytes:
    req = urllib.request.Request(url, data=body, headers={"User-Agent": AGENT, **(headers or {})})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()


def _load(name: str):
    path = DATA / name
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _save(name: str, value):
    DATA.mkdir(exist_ok=True)
    (DATA / name).write_text(json.dumps(value, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                             encoding="utf-8")


def _warn(what: str, err: Exception):
    print(f"warning: {what} not refreshed ({type(err).__name__}: {err}); using the saved copy")


def safe(text, limit: int = 24) -> str:
    """Text from outside drawn into a graphic: plain characters only, capped."""
    out = "".join(c if c.isascii() and c.isprintable() or c in "áéíóúüñÁÉÍÓÚÜÑ" else "?" for c in str(text))
    return out[:limit] + ("…" if len(out) > limit else "")


# ---------------------------------------------------------- contributions --

def contributions() -> dict:
    """{'YYYY-MM-DD': count} for the days GitHub reports. Needs GITHUB_TOKEN to refresh."""
    saved = _load("contributions.json") or {}
    token = os.environ.get("GITHUB_TOKEN")
    if token and not OFFLINE:
        query = ("query($login:String!){user(login:$login){contributionsCollection{contributionCalendar"
                 "{weeks{contributionDays{date contributionCount}}}}}}")
        try:
            raw = _get("https://api.github.com/graphql",
                       json.dumps({"query": query, "variables": {"login": LOGIN}}).encode(),
                       {"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
            weeks = json.loads(raw)["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
            for week in weeks:
                for day in week["contributionDays"]:
                    saved[day["date"]] = int(day["contributionCount"])
            keep = sorted(saved)[-(WEEKS + 2) * 7:]
            saved = {d: saved[d] for d in keep}
            _save("contributions.json", saved)
        except Exception as err:  # noqa: BLE001 - any failure falls back to the saved copy
            _warn("contributions", err)
    return saved


def activity_grid(days: dict, today: dt.date | None = None):
    """Weeks as columns (Sunday first), like GitHub's graph: levels 0-4, None for the future."""
    if not days:
        return None
    today = today or max(dt.date.fromisoformat(d) for d in days)
    sunday = today - dt.timedelta(days=(today.weekday() + 1) % 7)
    start = sunday - dt.timedelta(weeks=WEEKS - 1)
    window = [start + dt.timedelta(days=i) for i in range(WEEKS * 7)]
    # levels by quartile of the active days, so one huge day does not flatten the rest
    active = sorted(n for d in window if d <= today and (n := days.get(d.isoformat(), 0)) > 0)
    grid = []
    for w in range(WEEKS):
        column = []
        for d in window[w * 7:w * 7 + 7]:
            n = days.get(d.isoformat(), 0)
            if d > today:
                column.append(None)
            elif n == 0:
                column.append(0)
            else:
                rank = sum(1 for a in active if a <= n) / len(active)
                column.append(min(4, max(1, math.ceil(rank * 4))))
        grid.append(column)
    return grid


# --------------------------------------------------------------- writeups --

DIFFICULTY = [("fácil", "easy"), ("facil", "easy"), ("media", "medium"), ("difícil", "hard"),
              ("dificil", "hard"), ("insan", "insane")]


def parse_writeups(html: str) -> list:
    html = re.sub(r"\s+", " ", html)
    found, level = [], "medium"
    pattern = (r'<h2 class="wu-group">(.*?)</h2>'
               r'|<a href="(/writeups/[^"]+)">\s*<span class="wu-row-name">(.*?)</span>'
               r'\s*<span class="wu-row-meta">(.*?)</span>(.*?)</a>')
    for group, href, name, meta, rest in re.findall(pattern, html):
        if group:
            level = next((en for es, en in DIFFICULTY if es in group.lower()), "medium")
            continue
        parts = [p.strip() for p in re.sub(r"<[^>]+>", "|", meta).split("|") if p.strip(" /")]
        found.append({
            "name": safe(re.sub(r"<[^>]+>", "", name).strip(), 18),
            "url": SITE + href,
            "platform": safe(parts[0] if parts else "", 20),
            "os": safe(parts[-1] if len(parts) > 1 else "", 30),
            "difficulty": level,
            "steps": len(re.findall(r"<li>", rest)),
        })
    return found


def writeups() -> list:
    saved = _load("writeups.json") or []
    if not OFFLINE:
        try:
            fresh = parse_writeups(_get(WRITEUPS_URL).decode("utf-8"))
            if fresh:  # an empty parse means the page changed shape: keep what we had
                saved = fresh
                _save("writeups.json", saved)
            else:
                print("warning: no writeups found on the page; using the saved copy")
        except Exception as err:  # noqa: BLE001
            _warn("writeups", err)
    return saved


# --------------------------------------------------------------- honeypot --

def _tidy_stats(raw: dict) -> dict:
    """Keep only what the graphics use, with types checked. Raises on a bad shape."""
    stamp = dt.datetime.fromisoformat(str(raw["generated_at"]).replace("Z", "+00:00"))
    out = {
        "generated_at": stamp.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_hours": int(raw.get("window_hours", 24)),
        "connections": int(raw["connections"]),
        "unique_sources": int(raw["unique_sources"]),
        "login_attempts": int(raw["login_attempts"]),
        "countries": [],
        "usernames": [],
    }
    for c in list(raw.get("countries", []))[:8]:
        item = {"code": safe(c.get("code", "??"), 2).upper(), "name": safe(c.get("name", ""), 20),
                "count": int(c["count"])}
        if c.get("lat") is not None and c.get("lon") is not None:
            item["lat"], item["lon"] = round(float(c["lat"]), 2), round(float(c["lon"]), 2)
        out["countries"].append(item)
    for u in list(raw.get("usernames", []))[:5]:
        out["usernames"].append({"name": safe(u.get("name", ""), 16), "count": int(u["count"])})
    return out


def honeypot(now: dt.datetime | None = None):
    """Yesterday's numbers from the honeypot, or None when there are none worth showing.

    The server publishes them as a small JSON file (see tools/honeypot_stats.py).
    Numbers older than three days are not shown as if they were current.
    """
    saved = _load("honeypot.json")
    if not OFFLINE:
        try:
            saved = _tidy_stats(json.loads(_get(HONEYPOT_URL)))
            _save("honeypot.json", saved)
        except Exception as err:  # noqa: BLE001
            if saved:
                _warn("honeypot stats", err)
    if not saved:
        return None
    now = now or dt.datetime.now(dt.timezone.utc)
    age = now - dt.datetime.fromisoformat(saved["generated_at"].replace("Z", "+00:00"))
    return saved if age <= dt.timedelta(days=3) else None
