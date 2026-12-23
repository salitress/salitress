#!/usr/bin/env python3
"""Builds every graphic the profile README uses, in English and Spanish.

    pip install fonttools brotli uharfbuzz
    python3 tools/build.py

Each graphic has a wide version and a narrow one for phones; the READMEs
pick between them with <picture>. English goes to assets/, Spanish to
assets/es/ (the strings live in i18n.py).

Three things are live and refresh on every run (see data.py): the GitHub
activity in the header, the writeups listed on the website and, once the
server publishes them, yesterday's numbers from the honeypot. A scheduled
workflow runs this daily and commits whatever changed.
"""
import json
import re

import data
from engine import (BG, BG2, BG3, BLUE, FG, FG2, FG3, GREEN, LINE, LINE2, RED, ROOT,
                    Svg, arrow, face, lang, mark, mix, set_lang, tr, width)
from i18n import ES

SITE = "ADRIANSALAS.TECH"
ROLE = [("SYSADMIN", FG), ("/", RED), ("JUNIOR PENTESTER", FG), ("/", RED), ("eJPTv2", FG)]

# Filled in by main() before anything is drawn.
ACTIVITY = None   # weeks x days of activity levels, or None
WRITEUPS = []     # what the website lists
STATS = None      # honeypot numbers, or None while there are none


# --------------------------------------------------------------- header --

def outline_text(svg, x, y, s, size, cls):
    """Poster line drawn as a red outline, like the name on the website."""
    d, w = face("i900").outline(s, size, -0.035)
    svg.add(f'<path class="{cls}" transform="translate({x} {y})" d="{d}" fill="{BG2}" stroke="{RED}" '
            f'stroke-width="{size * 0.03:.1f}" paint-order="stroke" stroke-linejoin="round"/>')
    return w


MATRIX_RAMP = ":-=+*"                    # nothing, then four levels of activity
MATRIX_OPACITY = [.22, .5, .68, .85, 1]


def matrix(svg, x0, y0, grid, step=13.5):
    """GitHub activity as terminal glyphs: one column per week, Sunday on top."""
    grid = grid or [[0] * 7 for _ in range(data.WEEKS)]
    for i, ch in enumerate(MATRIX_RAMP):
        d, _ = face("mono").outline(ch, 13)
        svg.defs.append(f'<path id="m{i}" d="{d}"/>')
    bands = [[] for _ in range(6)]
    for c, column in enumerate(grid):
        for r, level in enumerate(column):
            if level is None:  # a day that has not happened yet
                continue
            bands[(c + 2 * r) % 6].append(
                f'<use href="#m{level}" x="{x0 + c * step:.1f}" y="{y0 + r * step * 1.25:.1f}" '
                f'opacity="{MATRIX_OPACITY[level]}"/>')
    for i, band in enumerate(bands):
        svg.add(f'<g class="tw" style="animation-delay:-{i * .8:.1f}s" fill="{RED}">{"".join(band)}</g>')


HEADER_CSS = (
    ".r{animation:rise 1.1s cubic-bezier(.16,1,.3,1) .1s both}.r2{animation-delay:.24s}.r3{animation-delay:.38s}"
    "@keyframes rise{from{transform:translateY(190px)}}"
    ".tw{animation:tw 4.8s ease-in-out infinite}@keyframes tw{50%{opacity:.55}}"
    ".cur{animation:cur 1.1s steps(1) infinite}@keyframes cur{50%{opacity:0}}"
)
HEADER_LABEL = "Adrián Salas Pérez. Sysadmin and junior pentester, eJPTv2. Red and blue team."

# Something for whoever reads the source instead of looking at the picture.
SOUVENIR = '<metadata id="not-just-a-picture">ZmxhZ3tyMzRkX2IzZjByM19ydW5uMW5nfQ==</metadata>'


def clip_line(svg, n, y_top, height):
    svg.defs.append(f'<clipPath id="l{n}"><rect x="0" y="{y_top}" width="{svg.w}" height="{height}"/></clipPath>')


def header():
    s = Svg(1200, 440, HEADER_LABEL, HEADER_CSS)
    s.head = SOUVENIR
    pad, size = 60, 140
    mark(s, pad, 42, 20)
    s.text(pad + 34, 59, "ADRIÁN SALAS", size=18, track=.14)
    s.text(1200 - pad, 59, SITE, size=18, fill=FG3, track=.14, anchor="end")
    s.text(1200 - pad, 88, "GITHUB ACTIVITY / LAST 22 WEEKS", size=15, fill=FG3, track=.08, anchor="end")
    matrix(s, 849, 108, ACTIVITY)

    b1, b2 = 196, 322
    clip_line(s, 1, b1 - 150, 156)
    clip_line(s, 2, b2 - 150, 158)
    d, _ = face("i900").outline("ADRIÁN", size, -0.055)
    s.add(f'<g clip-path="url(#l1)"><path class="r" transform="translate({pad - 6} {b1})" fill="{FG}" d="{d}"/></g>')
    s.add('<g clip-path="url(#l2)">')
    outline_text(s, pad - 3, b2, "SALAS PÉREZ", size, "r r2")
    s.add("</g>")

    s.add(f'<path d="M{pad} 362H{1200 - pad}" stroke="{LINE2}"/>')
    w = s.run(pad, 404, ROLE, size=20, track=.12)
    s.add(f'<rect class="cur" x="{pad + w + 10:.0f}" y="388" width="11" height="19" fill="{RED}"/>')
    s.run(1200 - pad, 404, [("RED", FG3), ("×", RED), ("BLUE TEAM", FG3)], size=20, track=.12, anchor="end")
    s.save("header.svg")


def header_mobile():
    s = Svg(640, 650, HEADER_LABEL, HEADER_CSS, rx=10)
    s.head = SOUVENIR
    pad, size = 40, 146
    mark(s, pad, 44, 24)
    s.text(pad + 40, 64, "ADRIÁN SALAS", size=22, track=.12)
    s.run(640 - pad, 64, [("RED", FG3), ("×", RED), ("BLUE", FG3)], size=22, track=.12, anchor="end")

    lines = [("ADRIÁN", 216, False), ("SALAS", 352, True), ("PÉREZ", 512, True)]
    for n, (word, base, outlined) in enumerate(lines, 1):
        clip_line(s, n, base - 152, 162)
        s.add(f'<g clip-path="url(#l{n})">')
        cls = "r" + (f" r{n}" if n > 1 else "")
        if outlined:
            outline_text(s, pad - 3, base, word, size, cls)
        else:
            d, _ = face("i900").outline(word, size, -0.055)
            s.add(f'<path class="{cls}" transform="translate({pad - 6} {base})" fill="{FG}" d="{d}"/>')
        s.add("</g>")

    s.add(f'<path d="M{pad} 556H{640 - pad}" stroke="{LINE2}"/>')
    w = s.run(pad, 604, ROLE, size=21, track=.08)
    s.add(f'<rect class="cur" x="{pad + w + 9:.0f}" y="587" width="12" height="20" fill="{RED}"/>')
    s.save("header-mobile.svg")


# -------------------------------------------------------------- buttons --

def button(name, label, shadow=None, dark=False, link=True):
    """The site's button: a flat slab with a hard offset shadow in a team colour."""
    size, padx, h, off = 21, 24, 50, 6
    tw = width(label, "i700", size, -0.015)
    w = padx * 2 + tw + (26 if link else 0)
    s = Svg(round(w + off), h + off, label, frame=False)
    if dark:
        s.add(f'<rect x="{off}" y="{off}" width="{w:.0f}" height="{h}" fill="{FG}"/>'
              f'<rect x="1" y="1" width="{w - 2:.0f}" height="{h - 2}" fill="{BG3}" stroke="{FG}" stroke-width="2"/>')
        ink = FG
    else:
        s.add(f'<rect x="{off}" y="{off}" width="{w:.0f}" height="{h}" fill="{shadow}"/>'
              f'<rect width="{w:.0f}" height="{h}" fill="{FG}"/>')
        ink = BG
    s.text(padx, 32.5, label, "i700", size, ink, track=-0.015)
    if link:
        arrow(s, padx + tw + 12, 18, 12, ink, "ne", 2.4)
    s.save(name)


def buttons():
    button("btn-web.svg", "adriansalas.tech", RED)
    button("btn-linkedin.svg", "LinkedIn", BLUE)
    button("btn-email.svg", "adrian@adriansalas.tech", dark=True, link=False)


# ------------------------------------------------------------ day/night --

PULSE = ".p{animation:p 2.4s ease-in-out infinite}@keyframes p{50%{opacity:.25}}"

DAY = dict(
    colour=BLUE, tag="BY DAY / BLUE", short="BY DAY", status=("PROD:", "UP", GREEN),
    head=("Sysadmin", "by day."),
    title="Systems Administrator",
    where="ICON Multimedia, Palencia. Since March 2026",
    items=["production servers", "Windows Server roles", "VMware vSphere + Proxmox",
           "pfSense: VLANs, firewall, NAT"],
)
NIGHT = dict(
    colour=RED, tag="BY NIGHT / RED", short="BY NIGHT", status=("LAB:", "BROKEN ON PURPOSE", RED),
    head=("Breaking my own", "lab by night."),
    title="Home lab",
    where="Proxmox, pfSense, VLANs, containers",
    items=["build the network, then attack it", "eJPTv2 certified, 88 %",
           "CPTS in progress, Hack The Box", "every box ends up in my notes"],
)
DAYNIGHT_LABEL = ("Sysadmin by day: Systems Administrator at ICON Multimedia in Palencia since March 2026, "
                  "running production servers, Windows Server, VMware vSphere, Proxmox and pfSense. "
                  "Breaking my own lab by night: a home lab on Proxmox and pfSense, eJPTv2 certified, CPTS in progress.")


def side(s, d, x, y, w, k=1.0, compact=False):
    """One half of the day/night panel. k scales type for the narrow version."""
    c = d["colour"]
    s.label_tag(x, y + 22 * k, d["short"] if compact else d["tag"], c, 16 * k)
    name, value, dot = d["status"]
    vw = width(value, "mono", 15 * k, .1)
    s.text(x + w, y + 22 * k, value, size=15 * k, fill=dot, track=.1, anchor="end")
    nw = width(name, "mono", 15 * k, .1)
    s.text(x + w - vw - 10 * k, y + 22 * k, name, size=15 * k, fill=FG3, track=.1, anchor="end")
    s.add(f'<circle class="p" cx="{x + w - vw - nw - 26 * k:.1f}" cy="{y + 16.5 * k:.1f}" r="{4.5 * k:.1f}" fill="{dot}"/>')

    size = 58 * k
    fit = min(1.0, w / max(width(t, "i900", size, -.03) for t in d["head"]))
    size *= fit
    y1 = y + 100 * k
    s.text(x - 2, y1, d["head"][0], "i900", size, FG, track=-.03)
    s.text(x - 2, y1 + size * 1.03, d["head"][1], "i900", size, c, track=-.03)

    y2 = y1 + size * 1.03 + 62 * k
    s.text(x, y2, d["title"], "i700", 23 * k, FG, track=-.01)
    s.text(x, y2 + 28 * k, d["where"], size=16 * k, fill=FG3)
    yy = y2 + 72 * k
    for item in d["items"]:
        s.add(f'<rect x="{x}" y="{yy - 10.5 * k:.1f}" width="{7 * k:.1f}" height="{7 * k:.1f}" fill="{c}"/>')
        s.text(x + 20 * k, yy, item, size=17.5 * k, fill=FG2)
        yy += 30 * k
    return yy


def daynight():
    w, h = 1200, 452
    s = Svg(w, h, DAYNIGHT_LABEL, PULSE, frame=False)
    s.defs.append(f'<clipPath id="f"><rect width="{w}" height="{h}" rx="8"/></clipPath>')
    s.add(f'<g clip-path="url(#f)"><path d="M0 0H614L586 {h}H0z" fill="{mix(BG2, BLUE, .07)}"/>'
          f'<path d="M614 0H{w}V{h}H586z" fill="{mix(BG2, RED, .06)}"/>'
          f'<path d="M614 0L586 {h}" stroke="{BG}" stroke-width="4"/></g>'
          f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="8" fill="none" stroke="{LINE}"/>')
    side(s, DAY, 56, 40, 490)
    side(s, NIGHT, 654, 40, 490)
    s.save("daynight.svg")


def daynight_mobile():
    w, k, top, bottom = 640, 1.36, 34, 10
    # measure the day half first: the night half starts where it ends
    end = side(Svg(w, 10, ""), DAY, 40, top, 560, k, compact=True)
    ph = round(end + bottom)
    h = round(ph + (end - top) + 60)
    s = Svg(w, h, DAYNIGHT_LABEL, PULSE, frame=False)
    s.defs.append(f'<clipPath id="f"><rect width="{w}" height="{h}" rx="10"/></clipPath>')
    s.add(f'<g clip-path="url(#f)"><path d="M0 0H{w}V{ph - 12}L0 {ph + 12}z" fill="{mix(BG2, BLUE, .07)}"/>'
          f'<path d="M0 {ph + 12}L{w} {ph - 12}V{h}H0z" fill="{mix(BG2, RED, .06)}"/>'
          f'<path d="M0 {ph + 12}L{w} {ph - 12}" stroke="{BG}" stroke-width="4"/></g>'
          f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{LINE}"/>')
    side(s, DAY, 40, top, 560, k, compact=True)
    side(s, NIGHT, 40, ph + 40, 560, k, compact=True)
    s.save("daynight-mobile.svg")


# ------------------------------------------------------------- palantir --

STAGES = [("00", "PING SWEEP"), ("01", "PORTS"), ("02", "ENUMERATION"), ("03", "UDP"),
          ("04", "BANNERS"), ("05", "FOOTPRINTING"), ("5b", "KNOWN EXPLOITS"),
          ("5c", "DEFAULT CREDS"), ("06", "WEB FUZZING"), ("07", "VHOSTS"), ("08", "REPORT")]
PALANTIR_FACTS = ["one Python 3 file", "stdlib-only core", "every external tool optional",
                  "HTML + Markdown report"]
PALANTIR_LABEL = ("palantir runs eleven read-only stages in one command: ping sweep, ports, enumeration, UDP, "
                  "banners, per-protocol footprinting, known exploits, default credentials, web fuzzing, vhosts "
                  "and report. Then it stops: exploitation is never automated.")
PALANTIR_CSS = (
    ".scan{animation:scan 9s cubic-bezier(.45,0,.3,1) infinite}"
    "@keyframes scan{0%{transform:scale(0)}6%{transform:scale(0)}70%,94%{transform:scale(1);opacity:1}100%{transform:scale(1);opacity:0}}"
    ".wall{animation:wall 9s linear infinite}@keyframes wall{0%,66%{opacity:.4}71%,94%{opacity:1}100%{opacity:.4}}"
)


def hatch(s, colour):
    s.defs.append(f'<pattern id="h" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
                  f'<rect width="5" height="12" fill="{colour}" opacity=".5"/></pattern>')


def slash_list(s, x, y, items, size, colour=FG2, sep=FG3, anchor="start"):
    parts = []
    for i, item in enumerate(items):
        if i:
            parts.append(("/", sep))
        parts.append((item, colour))
    return s.run(x, y, parts, size=size, anchor=anchor)


def palantir():
    s = Svg(1200, 408, PALANTIR_LABEL, PALANTIR_CSS)
    hatch(s, RED)
    s.run(60, 66, [("$", RED), ("sudo ./palantir.py", FG), ("<target>", FG3)], size=21)
    s.label_tag(1140, 64, "RED TEAM / READ-ONLY", RED, 16, anchor="end")

    x0, step, ty = 100, 80, 210
    stop = x0 + step * (len(STAGES) - 1) + 62
    s.add(f'<path d="M{x0} {ty}H{stop}" stroke="{LINE2}" stroke-width="3"/>'
          f'<rect class="scan" style="transform-origin:{x0}px {ty}px" x="{x0}" y="{ty - 1.5}" width="{stop - x0}" height="3" fill="{RED}"/>')
    for i, (num, name) in enumerate(STAGES):
        x = x0 + i * step
        up = i % 2 == 0
        y_num, y_name = (ty - 64, ty - 40) if up else (ty + 54, ty + 78)
        t0, t1 = (ty - 28, ty - 9) if up else (ty + 9, ty + 34)
        s.add(f'<path d="M{x} {t0}V{t1}" stroke="{LINE2}"/>'
              f'<rect x="{x - 6}" y="{ty - 6}" width="12" height="12" fill="{FG}"/>')
        s.text(x, y_num, num, size=15, fill=FG3, anchor="middle")
        s.text(x, y_name, name, size=16, fill=FG, anchor="middle", track=.05)

    # the buffer stop: recon ends here
    wx, wy, ww, wh = stop, ty - 70, 1140 - stop, 140
    s.add(f'<g class="wall"><rect x="{wx + 6}" y="{wy}" width="{ww - 6}" height="{wh}" fill="url(#h)"/>'
          f'<rect x="{wx}" y="{wy}" width="6" height="{wh}" fill="{RED}"/></g>'
          f'<rect x="{wx + 14}" y="{ty - 34}" width="{ww - 22}" height="68" fill="{BG2}"/>')
    cx = wx + 3 + ww / 2
    s.text(cx, ty - 7, "EXPLOITATION", size=15.5, fill=RED, anchor="middle", track=.08)
    s.text(cx, ty + 19, "IS YOUR CALL", size=15.5, fill=FG, anchor="middle", track=.08)

    s.add(f'<path d="M60 328H1140" stroke="{LINE}"/>')
    slash_list(s, 60, 368, PALANTIR_FACTS, 17)
    s.save("palantir.svg")


def palantir_mobile():
    step, y0 = 54, 172
    yb = y0 + step * (len(STAGES) - 1) + 54
    s = Svg(640, yb + 130, PALANTIR_LABEL, PALANTIR_CSS, rx=10)
    hatch(s, RED)
    s.run(40, 70, [("$", RED), ("sudo ./palantir.py", FG), ("<target>", FG3)], size=24)
    s.label_tag(40, 114, "RED TEAM / READ-ONLY", RED, 20)
    x = 56
    s.add(f'<path d="M{x} {y0}V{yb}" stroke="{LINE2}" stroke-width="3"/>'
          f'<rect class="scan" style="transform-origin:{x}px {y0}px" x="{x - 1.5}" y="{y0}" width="3" height="{yb - y0}" fill="{RED}"/>')
    for i, (num, name) in enumerate(STAGES):
        y = y0 + i * step
        s.add(f'<rect x="{x - 7}" y="{y - 7}" width="14" height="14" fill="{FG}"/>')
        s.text(x + 34, y + 8, num, size=21, fill=FG3)
        s.text(x + 86, y + 8, name, size=23, fill=FG, track=.06)
    s.add(f'<g class="wall"><rect x="40" y="{yb + 6}" width="560" height="84" fill="url(#h)"/>'
          f'<rect x="40" y="{yb}" width="560" height="6" fill="{RED}"/></g>'
          f'<rect x="74" y="{yb + 22}" width="492" height="52" fill="{BG2}"/>')
    s.run(320, yb + 56, [("EXPLOITATION", RED), ("IS YOUR CALL", FG)], size=21, track=.07, anchor="middle")
    s.save("palantir-mobile.svg")


# ------------------------------------------------------------- writeups --

WRITEUPS_LABEL = "{n} Hack The Box writeups, retired machines only: {names}. Read them on adriansalas.tech."
LEVELS = {"easy": 1, "medium": 2, "hard": 3, "insane": 4}
SHOWN = 7  # cards; the eighth slot is the link to the website


def writeups_label():
    return tr(WRITEUPS_LABEL).format(n=len(WRITEUPS), names=", ".join(w["name"] for w in WRITEUPS))


def os_tag(text):
    return text.replace("Active Directory", "AD").replace(", ", " / ").upper()


def meter(s, x, y, level, size):
    """Difficulty as filled squares, right-aligned at x."""
    for i in range(3):
        on = i < min(level, 3)
        s.add(f'<rect x="{x - (3 - i) * size * 1.5 + size * .5:.1f}" y="{y:.1f}" width="{size}" height="{size}" '
              f'fill="{RED if on else "none"}" stroke="{RED if on else LINE2}"/>')


def writeups_head(s, x, y, k=1.0):
    nw = s.text(x - 3, y, f"{len(WRITEUPS):02d}", "i900", 84 * k, FG, track=-.05)
    s.text(x + nw + 18 * k, y - 32 * k, "Hack The Box writeups", "i800", 27 * k, FG, track=-.02)
    s.text(x + nw + 18 * k, y - 5 * k, "retired machines only, mostly Active Directory", size=16 * k, fill=FG3)


def cta(s, x, y, w, h, size):
    """The website's button: bone slab, hard red shadow."""
    s.add(f'<rect x="{x + 6}" y="{y + 6}" width="{w - 6}" height="{h - 6}" fill="{RED}"/>'
          f'<rect x="{x}" y="{y}" width="{w - 6}" height="{h - 6}" fill="{FG}"/>')
    tw = s.text(x + 18, y + h * .44, "Read them all", "i800", size, BG, track=-.02)
    arrow(s, x + 18 + tw + 12, y + h * .44 - size * .62, size * .56, BG, "ne", 2.6)
    s.text(x + 18, y + h * .44 + size * 1.05, "adriansalas.tech/writeups", size=size * .56, fill=BG3)


def writeups():
    cols, gap, cw, ch, y0 = 4, 16, 258, 104, 196
    cells = WRITEUPS[:SHOWN]
    rows = -(-(len(cells) + 1) // cols)
    s = Svg(1200, y0 + rows * (ch + gap) - gap + 48, writeups_label())
    s.label_tag(1140, 64, "RED TEAM / WRITEUPS", RED, 16, anchor="end")
    writeups_head(s, 60, 152)
    for i in range(len(cells) + 1):
        x, y = 60 + (i % cols) * (cw + gap), y0 + (i // cols) * (ch + gap)
        if i == len(cells):
            cta(s, x, y, cw, ch, 25)
            break
        w = cells[i]
        s.add(f'<rect x="{x + .5}" y="{y + .5}" width="{cw - 1}" height="{ch - 1}" fill="{BG3}" stroke="{LINE}"/>')
        meter(s, x + cw - 14, y + 18, LEVELS.get(w["difficulty"], 2), 9)
        s.text(x + 18, y + 42, w["name"], "i800", 25, FG, track=-.02)
        s.text(x + 18, y + 67, os_tag(w["os"]), size=14.5, fill=FG2, track=.05)
        s.text(x + 18, y + 88, f'{tr(w["difficulty"].upper())} · {w["steps"]} {tr("STEPS")}', size=13.5, fill=FG3,
               track=.05)
    s.save("writeups.svg")


def writeups_mobile():
    rh, y0 = 82, 236
    cells = WRITEUPS[:SHOWN]
    s = Svg(640, y0 + len(cells) * rh + 150, writeups_label(), rx=10)
    s.label_tag(40, 68, "RED TEAM / WRITEUPS", RED, 20)
    nw = s.text(37, 176, f"{len(WRITEUPS):02d}", "i900", 100, FG, track=-.05)
    first, second = ("Writeups de", "Hack The Box") if lang() == "es" else ("Hack The Box", "writeups")
    s.text(40 + nw + 18, 134, first, "i800", 34, FG, track=-.02)
    s.text(40 + nw + 18, 172, second, "i800", 34, FG, track=-.02)
    for i, w in enumerate(cells):
        y = y0 + i * rh
        s.add(f'<rect x="40.5" y="{y + .5}" width="559" height="{rh - 11}" fill="{BG3}" stroke="{LINE}"/>')
        meter(s, 584, y + 18, LEVELS.get(w["difficulty"], 2), 11)
        s.text(60, y + 34, w["name"], "i800", 29, FG, track=-.02)
        s.text(60, y + 59, f'{os_tag(w["os"])} · {tr(w["difficulty"].upper())}', size=17, fill=FG3, track=.05)
    cta(s, 40, y0 + len(cells) * rh + 8, 560, 96, 30)
    s.save("writeups-mobile.svg")


# ------------------------------------------------------------- honeypot --

MINUS = "#F26D6D"

# (time, event, colour, detail, short detail for the narrow version)
LOG = [("21:03:11", "session.connect", FG2, "203.0.113.47   libssh client", "203.0.113.47"),
       ("21:03:12", "login.failed", MINUS, "203.0.113.47   attempt 1", "203.0.113.47"),
       ("21:03:13", "login.failed", MINUS, "203.0.113.47   attempt 2", "203.0.113.47"),
       ("21:03:15", "login.success", GREEN, "198.51.100.23  decoy shell", "198.51.100.23"),
       ("21:03:16", "command.input", BLUE, "uname -a", "uname -a"),
       ("21:03:18", "command.input", BLUE, "cat /proc/cpuinfo", "cat /proc/cpuinfo"),
       ("21:03:18", "telegram.alert", RED, "alert sent", "alert sent")]
FLOW = [("ATTACKER", "ssh to port 22, from anywhere", RED),
        ("PFSENSE", "double NAT, isolated VLAN", FG),
        ("COWRIE", "decoy SSH, logs everything typed", FG),
        ("ELASTICSEARCH", "Filebeat + native ingest pipelines", FG),
        ("KIBANA", "public dashboard", GREEN)]
BRANCH = ("TELEGRAM BOT", "Python, real-time alert")
SAMPLE_NOTE = "// simulated sample, RFC 5737 addresses. Real data: live dashboard"
HONEYPOT_LABEL = ("Honeypot SIEM: attackers reach a Cowrie SSH decoy through pfSense on an isolated VLAN. Filebeat and "
                  "native ingest pipelines feed Elasticsearch, Kibana shows it on a public dashboard, and a Python "
                  "bot sends real-time alerts to Telegram. The log shown is a simulated sample.")


def honeypot_css(n, travel):
    css = "".join(f".a{i}{{animation:a{i} 16s linear infinite}}"
                  f"@keyframes a{i}{{0%,{2 + i * 5}%{{opacity:0}}{3 + i * 5}%,100%{{opacity:1}}}}" for i in range(n))
    return (css + PULSE + ".cur{animation:cur 1.1s steps(1) infinite}@keyframes cur{50%{opacity:0}}"
            f".pk{{animation:pk 5s cubic-bezier(.5,0,.5,1) infinite}}"
            f"@keyframes pk{{0%{{transform:translateY(0);opacity:0}}8%{{opacity:1}}88%{{opacity:1}}"
            f"100%{{transform:translateY({travel}px);opacity:0}}}}")


def terminal(s, x, y, w, h, size, lh, short=False):
    ch = size * .6
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{BG}" stroke="{LINE2}"/>'
          f'<path d="M{x} {y + lh * 1.25:.0f}h{w}" stroke="{LINE2}"/>')
    for i in range(3):
        s.add(f'<rect x="{x + 16 + i * size * 1.05:.1f}" y="{y + lh * .62 - size * .3:.1f}" width="{size * .6:.1f}" '
              f'height="{size * .6:.1f}" fill="{LINE2}"/>')
    s.text(x + w - 16, y + lh * .62 + size * .3, "cowrie.json: tail -f", size=size * .92, fill=FG3, anchor="end")
    yy = y + lh * 2.3
    for i, (t, ev, colour, detail, brief) in enumerate(LOG):
        s.add(f'<g class="a{i}">')
        s.text(x + 18, yy, t, size=size, fill=FG3)
        s.text(x + 18 + ch * 10, yy, ev, size=size, fill=colour)
        s.text(x + 18 + ch * 27, yy, brief if short else detail, size=size, fill=FG)
        s.add("</g>")
        yy += lh
    s.add(f'<rect class="cur" x="{x + 18}" y="{yy - size * .85:.1f}" width="{ch:.1f}" height="{size:.1f}" fill="{FG2}"/>')


def flow(s, x, y, step, k=1.0):
    ys = [y + i * step for i in range(len(FLOW))]
    ys[3] += 44 * k
    ys[4] += 44 * k
    s.add(f'<path d="M{x} {ys[0]}V{ys[-1]}" stroke="{LINE2}" stroke-width="2"/>'
          f'<rect class="pk" x="{x - 4}" y="{ys[0] - 4}" width="8" height="8" fill="{RED}"/>')
    for (name, note, colour), yy in zip(FLOW, ys):
        s.add(f'<rect x="{x - 6 * k:.1f}" y="{yy - 6 * k:.1f}" width="{12 * k:.1f}" height="{12 * k:.1f}" fill="{colour}"/>')
        w = s.text(x + 26 * k, yy + 6 * k, name, size=18 * k, fill=FG, track=.08)
        if name == "KIBANA":
            s.add(f'<circle class="p" cx="{x + 26 * k + w + 18 * k:.1f}" cy="{yy:.1f}" r="{4.5 * k:.1f}" fill="{GREEN}"/>')
            s.text(x + 26 * k + w + 30 * k, yy + 5.5 * k, "LIVE", size=14 * k, fill=GREEN, track=.1)
        s.text(x + 26 * k, yy + 29 * k, note, size=16 * k, fill=FG3)
    by = ys[2] + 66 * k
    s.add(f'<path d="M{x} {by:.1f}h{20 * k:.1f}" stroke="{RED}" stroke-width="2"/>')
    bw = s.text(x + 30 * k, by + 5 * k, BRANCH[0], size=15 * k, fill=RED, track=.08)
    s.text(x + 30 * k + bw + 12 * k, by + 5 * k, BRANCH[1], size=15 * k, fill=FG3)
    return ys[-1]


LIVE_LABEL = ("Honeypot SIEM: attackers reach a Cowrie SSH decoy through pfSense on an isolated VLAN. Filebeat and "
              "native ingest pipelines feed Elasticsearch, Kibana shows it on a public dashboard, and a Python "
              "bot sends real-time alerts to Telegram. In the last {h} hours: {c} connections from {u} sources "
              "and {l} login attempts.")
LIVE_NOTE = "// real numbers from my honeypot, as of {when} UTC"


def num(n):
    """1234567 -> 1,234,567 (1.234.567 in Spanish)."""
    text = f"{n:,}"
    return text.replace(",", ".") if lang() == "es" else text


def honeypot_label():
    if not STATS:
        return HONEYPOT_LABEL
    return tr(LIVE_LABEL).format(h=STATS["window_hours"], c=num(STATS["connections"]),
                                 u=num(STATS["unique_sources"]), l=num(STATS["login_attempts"]))


def live_note(short=False):
    template = "// real numbers, as of {when} UTC" if short else LIVE_NOTE
    return tr(template).format(when=STATS["generated_at"][:16].replace("T", " "))


def ranking(s, x, y, w, title, rows, colour, size, lh):
    """A titled top-five: label, count, and a thin bar for scale."""
    s.text(x, y, title, size=size * .86, fill=FG3, track=.1)
    top = max((n for _, _, n in rows), default=1) or 1
    for i, (code, name, n) in enumerate(rows[:5]):
        yy = y + lh * (i + 1.15)
        cx = x
        if code:
            cx += s.text(x, yy, code, size=size, fill=FG3) + size * .7
        s.text(cx, yy, name, size=size, fill=FG)
        s.text(x + w, yy, num(n), size=size, fill=FG2, anchor="end")
        s.add(f'<rect x="{x}" y="{yy + size * .42:.1f}" width="{w}" height="2" fill="{LINE}"/>'
              f'<rect x="{x}" y="{yy + size * .42:.1f}" width="{max(2, w * n / top):.1f}" height="2" fill="{colour}"/>')


def board(s, x, y, w, h, size, lh, stacked=False):
    """Yesterday on the honeypot, in the same frame the sample log uses."""
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{BG}" stroke="{LINE2}"/>'
          f'<path d="M{x} {y + lh * 1.25:.0f}h{w}" stroke="{LINE2}"/>')
    for i in range(3):
        s.add(f'<rect x="{x + 16 + i * size * 1.05:.1f}" y="{y + lh * .62 - size * .3:.1f}" width="{size * .6:.1f}" '
              f'height="{size * .6:.1f}" fill="{LINE2}"/>')
    s.text(x + w - 16, y + lh * .62 + size * .3, tr("cowrie: last {h} h").format(h=STATS["window_hours"]),
           size=size * .92, fill=FG3, anchor="end")
    pad = 22
    third = (w - 2 * pad) / 3
    figures = [("CONNECTIONS", STATS["connections"]), ("UNIQUE SOURCES", STATS["unique_sources"]),
               ("LOGIN ATTEMPTS", STATS["login_attempts"])]
    big = size * 3
    fit = min(1.0, (third - 30) / max(width(num(n), "i900", big, -.04) for _, n in figures))
    yn = y + lh * 1.25 + big * 1.12
    for i, (label, n) in enumerate(figures):
        s.text(x + pad + i * third - 2, yn, num(n), "i900", big * fit, FG, track=-.04)
        s.text(x + pad + i * third, yn + size * 1.6, label, size=size * .82, fill=FG3, track=.08)
    yl = yn + size * 3.1
    s.add(f'<path d="M{x} {yl:.0f}h{w}" stroke="{LINE2}"/>')
    origins = [(c["code"], c["name"], c["count"]) for c in STATS["countries"]]
    users = [("", u["name"], u["count"]) for u in STATS["usernames"]]
    if stacked:
        ranking(s, x + pad, yl + lh, w - 2 * pad, "TOP ORIGINS", origins, RED, size, lh)
        ranking(s, x + pad, yl + lh * 7.4, w - 2 * pad, "MOST TRIED USERNAMES", users, BLUE, size, lh)
    else:
        half = (w - 3 * pad) / 2
        ranking(s, x + pad, yl + lh, half, "TOP ORIGINS", origins, RED, size, lh)
        ranking(s, x + 2 * pad + half, yl + lh, half, "MOST TRIED USERNAMES", users, BLUE, size, lh)


def honeypot():
    step = 62
    s = Svg(1200, 474, honeypot_label(), honeypot_css(len(LOG), step * 4 + 44))
    s.label_tag(1140, 64, "BLUE TEAM / DETECTION", BLUE, 16, anchor="end")
    if STATS:
        board(s, 50, 50, 660, 340, 15.5, 27)
        s.text(50, 426, live_note(), size=15.5, fill=FG3)
    else:
        terminal(s, 50, 50, 660, 340, 16.5, 34)
        s.text(50, 426, SAMPLE_NOTE, size=15.5, fill=FG3)
    flow(s, 768, 120, step)
    s.save("honeypot.svg")


def honeypot_mobile():
    step, k = 88, 1.4
    top = 664 if STATS else 392
    s = Svg(640, top + 698, honeypot_label(), honeypot_css(len(LOG), step * 4 + 44 * k), rx=10)
    s.label_tag(40, 68, "BLUE TEAM / DETECTION", BLUE, 20)
    if STATS:
        board(s, 40, 98, 560, top, 19, 36, stacked=True)
        s.text(40, 98 + top + 36, live_note(short=True), size=19, fill=FG3)
    else:
        terminal(s, 40, 98, 560, top, 20, 40, short=True)
        s.text(40, 98 + top + 36, "// simulated sample, RFC 5737 addresses", size=19, fill=FG3)
    flow(s, 62, top + 202, step, k)
    s.save("honeypot-mobile.svg")


# -------------------------------------------------------------- roadmap --

# (name, who, note, state, colour)   state: done | now | todo
STOPS = [("SMR", "Systems & networks", "2022 – 2024", "done", BLUE),
         ("ASIR", "Network sysadmin", "2024 – 2026", "done", BLUE),
         ("eJPTv2", "INE Security", "88 % · Sep 2026", "done", RED),
         ("CPTS", "Hack The Box", "in progress", "now", RED),
         ("CWES", "Hack The Box", "next", "todo", RED),
         ("OSCP", "OffSec", "after that", "todo", RED),
         ("OSEP", "OffSec", "the long game", "todo", RED)]
ROADMAP_LABEL = ("The road so far: SMR and ASIR vocational diplomas done, eJPTv2 passed with 88 % in September 2026, "
                 "CPTS in progress, then CWES, OSCP and OSEP.")
ROADMAP_CSS = (
    ".march{animation:march 1.2s linear infinite}@keyframes march{to{stroke-dashoffset:-20}}"
    ".ring{transform-box:fill-box;transform-origin:center;animation:ring 2.4s ease-out infinite}"
    "@keyframes ring{from{transform:scale(1);opacity:.9}to{transform:scale(2.5);opacity:0}}"
)


def stop_node(s, x, y, state, colour, r=9):
    if state == "done":
        s.add(f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="{colour}"/>'
              f'<path d="M{x - r * .45:.1f} {y + r * .05:.1f}l{r * .32:.1f} {r * .34:.1f}l{r * .6:.1f} -{r * .68:.1f}" '
              f'fill="none" stroke="{BG2}" stroke-width="{r * .28:.1f}"/>')
    elif state == "now":
        s.add(f'<rect class="ring" x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="none" stroke="{colour}" stroke-width="2"/>'
              f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="{BG2}" stroke="{colour}" stroke-width="2.5"/>'
              f'<rect x="{x - r * .4:.1f}" y="{y - r * .4:.1f}" width="{r * .8:.1f}" height="{r * .8:.1f}" fill="{colour}"/>')
    else:
        s.add(f'<rect x="{x - r + 1}" y="{y - r + 1}" width="{2 * r - 2}" height="{2 * r - 2}" fill="{BG2}" stroke="{FG3}" stroke-width="2"/>')


def roadmap():
    s = Svg(1200, 280, ROADMAP_LABEL, ROADMAP_CSS)
    x0, step, y = 100, 167, 124
    xs = [x0 + i * step for i in range(len(STOPS))]
    s.defs.append(f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{xs[1]}" x2="{xs[2]}">'
                  f'<stop stop-color="{BLUE}"/><stop offset="1" stop-color="{RED}"/></linearGradient>')
    s.label_tag(xs[0] - 9, 66, "VOCATIONAL DIPLOMAS", BLUE, 15.5)
    s.label_tag(xs[2] - 9, 66, "OFFENSIVE SECURITY CERTS", RED, 15.5)
    s.add(f'<path d="M{xs[0]} {y}H{xs[2]}" stroke="url(#g)" stroke-width="3"/>'
          f'<path class="march" d="M{xs[2]} {y}H{xs[3]}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 10"/>'
          f'<path d="M{xs[3]} {y}H{xs[-1]}" stroke="{LINE2}" stroke-width="3" stroke-dasharray="3 9"/>')
    for x, (name, who, note, state, colour) in zip(xs, STOPS):
        stop_node(s, x, y, state, colour)
        todo = state == "todo"
        s.text(x, y + 58, name, "i800", 29, FG2 if todo else FG, anchor="middle", track=-.02)
        s.text(x, y + 86, who, size=15, fill=FG3 if todo else FG2, anchor="middle")
        s.text(x, y + 111, note, size=15, fill=RED if state == "now" else FG3, anchor="middle")
    s.save("roadmap.svg")


def roadmap_mobile():
    step, y0, x = 96, 84, 60
    ys = [y0 + i * step for i in range(len(STOPS))]
    s = Svg(640, ys[-1] + 84, ROADMAP_LABEL, ROADMAP_CSS, rx=10)
    s.defs.append(f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{ys[1]}" y2="{ys[2]}">'
                  f'<stop stop-color="{BLUE}"/><stop offset="1" stop-color="{RED}"/></linearGradient>')
    s.add(f'<path d="M{x} {ys[0]}V{ys[2]}" stroke="url(#g)" stroke-width="3"/>'
          f'<path class="march" d="M{x} {ys[2]}V{ys[3]}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 10"/>'
          f'<path d="M{x} {ys[3]}V{ys[-1]}" stroke="{LINE2}" stroke-width="3" stroke-dasharray="3 9"/>')
    for y, (name, who, note, state, colour) in zip(ys, STOPS):
        stop_node(s, x, y, state, colour, 11)
        todo = state == "todo"
        s.text(x + 42, y + 8, name, "i800", 36, FG2 if todo else FG, track=-.02)
        s.text(x + 42, y + 40, who, size=21, fill=FG3 if todo else FG2)
        s.text(600, y + 6, note, size=20, fill=RED if state == "now" else FG3, anchor="end")
    s.save("roadmap-mobile.svg")


# --------------------------------------------------------------- footer --

OPEN_TO = "Open to junior roles in pentesting or SOC"
FOOTER_LABEL = OPEN_TO + ". On-site in Spain or remote. Spanish native, English B2."


def footer():
    s = Svg(1200, 124, FOOTER_LABEL, PULSE)
    s.add(f'<circle class="p" cx="66" cy="42" r="5" fill="{GREEN}"/>')
    s.text(82, 47.5, "AVAILABLE", size=16, fill=GREEN, track=.12)
    s.text(58, 92, OPEN_TO, "i800", 31, FG, track=-.025)
    slash_list(s, 1140, 50, ["SPAIN ON-SITE", "REMOTE"], 16.5, anchor="end")
    slash_list(s, 1140, 88, ["SPANISH NATIVE", "ENGLISH B2"], 16.5, anchor="end")
    s.save("footer.svg")


def footer_mobile():
    s = Svg(640, 280, FOOTER_LABEL, PULSE, rx=10)
    s.add(f'<circle class="p" cx="48" cy="56" r="6" fill="{GREEN}"/>')
    s.text(66, 63, "AVAILABLE", size=20, fill=GREEN, track=.12)
    s.text(38, 118, "Open to junior roles", "i800", 40, FG, track=-.025)
    s.text(38, 164, "in pentesting or SOC", "i800", 40, FG, track=-.025)
    slash_list(s, 40, 212, ["SPAIN ON-SITE", "REMOTE"], 21)
    slash_list(s, 40, 244, ["SPANISH NATIVE", "ENGLISH B2"], 21)
    s.save("footer-mobile.svg")


# --------------------------------------------------------------- README --

def block(text, name, body):
    """Replace what sits between <!-- name:start --> and <!-- name:end -->."""
    pattern = re.compile(rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"README is missing the {name} markers")
    return pattern.sub(lambda m: m.group(1) + body + m.group(2), text)


def attack_map():
    """Where the attempts came from, as GeoJSON: GitHub draws it as a map."""
    spots = [c for c in (STATS or {}).get("countries", []) if "lat" in c]
    if not spots:
        return ""
    features = [{"type": "Feature",
                 "properties": {"name": c["name"] or c["code"], "attempts": c["count"]},
                 "geometry": {"type": "Point", "coordinates": [c["lon"], c["lat"]]}} for c in spots]
    return "```geojson\n" + json.dumps({"type": "FeatureCollection", "features": features}, indent=1) + "\n```\n"


def update_readmes():
    links = " · ".join(f'[{w["name"]}]({w["url"]})' for w in WRITEUPS) + "\n"
    for name in ("README.md", "README.es.md"):
        path = ROOT / name
        text = path.read_text(encoding="utf-8")
        text = block(text, "writeups", links)
        text = block(text, "honeypot-map", attack_map())
        path.write_text(text, encoding="utf-8")


def graphics():
    header()
    header_mobile()
    daynight()
    daynight_mobile()
    palantir()
    palantir_mobile()
    writeups()
    writeups_mobile()
    honeypot()
    honeypot_mobile()
    roadmap()
    roadmap_mobile()
    footer()
    footer_mobile()


def main():
    global ACTIVITY, WRITEUPS, STATS
    ACTIVITY = data.activity_grid(data.contributions())
    WRITEUPS = data.writeups()
    STATS = data.honeypot()

    set_lang("en")
    buttons()  # no words to translate: both languages share them
    graphics()
    set_lang("es", ES)
    graphics()
    set_lang("en")
    update_readmes()


if __name__ == "__main__":
    main()
