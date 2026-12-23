"""Tiny SVG toolkit for the profile README graphics.

Text is converted to outlines, so every graphic renders the same on any
machine: GitHub shows SVGs through <img>, where web fonts cannot load.

The fonts are the two the website uses, Inter and JetBrains Mono (both
under the SIL Open Font License, see tools/fonts/).
"""
from __future__ import annotations

import io
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
FONTS = Path(__file__).resolve().parent / "fonts"

# Language of the build. Every string that is drawn goes through tr().
_lang, _table = "en", {}


def set_lang(lang: str, table: dict | None = None):
    global _lang, _table
    _lang, _table = lang, table or {}


def lang() -> str:
    return _lang


def tr(s: str) -> str:
    return _table.get(s, s)


# Palette: the same tokens as the website's stylesheet.
BG, BG2, BG3 = "#09090B", "#101012", "#17171A"
LINE, LINE2 = "#232327", "#37373D"
FG, FG2, FG3 = "#F1EEE8", "#A8A8AD", "#8A8A92"
RED, BLUE, GREEN = "#FF4B3A", "#4C8DFF", "#3DD68C"

REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def mix(a: str, b: str, t: float) -> str:
    """Blend hex colour a towards b by t (0..1)."""
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(pa, pb))


def _font(name: str) -> TTFont:
    return TTFont(FONTS / name)


def _sfnt(tt: TTFont) -> bytes:
    """Plain TrueType bytes: HarfBuzz cannot read WOFF2."""
    out = io.BytesIO()
    tt.flavor = None
    tt.save(out)
    return out.getvalue()


class Face:
    def __init__(self, data: bytes, features: dict | None = None):
        self.tt = TTFont(io.BytesIO(data))
        self.glyphs = self.tt.getGlyphSet()
        self.upm = self.tt["head"].unitsPerEm
        self.hb = hb.Font(hb.Face(data))
        self.features = features or {}

    def shape(self, text: str, size: float, track: float = 0.0):
        """Return ([(glyph id, x, y), ...], advance width). track is in em."""
        buf = hb.Buffer()
        buf.add_str(tr(text))
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, self.features)
        k = size / self.upm
        x, out = 0.0, []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            if info.codepoint == 0:
                raise ValueError(f"font has no glyph for a character in {text!r}")
            out.append((info.codepoint, x + pos.x_offset * k, -pos.y_offset * k))
            x += pos.x_advance * k + track * size
        return out, x - track * size

    def glyph(self, gid: int, size: float, dx: float = 0.0, dy: float = 0.0) -> str:
        k = size / self.upm
        digits = 1 if size >= 40 else 2
        pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{round(v, digits):g}")
        self.glyphs[self.tt.getGlyphName(gid)].draw(TransformPen(pen, (k, 0, 0, -k, dx, dy)))
        return pen.getCommands()

    def outline(self, text: str, size: float, track: float = 0.0):
        """Return (one path for the whole string, at the origin; advance width)."""
        glyphs, w = self.shape(text, size, track)
        return "".join(self.glyph(g, size, x, y) for g, x, y in glyphs), w


_faces: dict[str, Face] = {}


def face(name: str) -> Face:
    """'mono', or 'i400'..'i900' for an Inter weight."""
    if name not in _faces:
        if name == "mono":
            _faces[name] = Face(_sfnt(_font("JetBrainsMono-Latin.woff2")),
                                {"calt": False, "liga": False})
        else:
            vf = _font("Inter-Latin.woff2")
            _faces[name] = Face(_sfnt(instancer.instantiateVariableFont(vf, {"wght": int(name[1:])})))
    return _faces[name]


def width(text: str, f: str = "mono", size: float = 18, track: float = 0.0) -> float:
    return face(f).outline(text, size, track)[1]


class Svg:
    def __init__(self, w: int, h: int, label: str, css: str = "", frame: bool = True,
                 bg: str = BG2, rx: int = 8):
        self.w, self.h, self.label, self.css = w, h, tr(label), css
        self.head = ""  # extra elements placed right after <title>
        self.defs: list[str] = []
        self.glyph_ids: dict = {}
        self.body: list[str] = []
        if frame:
            self.add(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" '
                     f'fill="{bg}" stroke="{LINE}"/>')

    def add(self, s: str):
        self.body.append(s)

    def text(self, x: float, y: float, s: str, f: str = "mono", size: float = 18,
             fill: str = FG, anchor: str = "start", track: float = 0.0, attrs: str = "") -> float:
        """Draw s with its baseline at y. Returns the advance width.

        Small text reuses one outline per glyph (<use>), which keeps files light.
        """
        fc = face(f)
        glyphs, w = fc.shape(s, size, track)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        if size >= 40:
            d = "".join(fc.glyph(g, size, gx, gy) for g, gx, gy in glyphs)
            self.add(f'<path transform="translate({x:.1f} {y:.1f})" fill="{fill}" d="{d}" {attrs}/>')
            return w
        uses = []
        for g, gx, gy in glyphs:
            d = fc.glyph(g, size)
            if not d:
                continue
            key = (f, g, size)
            if key not in self.glyph_ids:
                self.glyph_ids[key] = f"g{len(self.glyph_ids):x}"
                self.defs.append(f'<path id="{self.glyph_ids[key]}" d="{d}"/>')
            pos = f' x="{gx:.2f}"'.replace(".00", "") if gx else ""
            pos += f' y="{gy:.2f}"' if gy else ""
            uses.append(f'<use href="#{self.glyph_ids[key]}"{pos}/>')
        self.add(f'<g transform="translate({x:.1f} {y:.1f})" fill="{fill}" {attrs}>{"".join(uses)}</g>')
        return w

    def run(self, x: float, y: float, parts, f: str = "mono", size: float = 18,
            track: float = 0.0, anchor: str = "start", gap: float | None = None) -> float:
        """Draw [(text, colour), ...] as one line, a word space apart. Returns the width."""
        if gap is None:
            gap = width(" ", f, size) + 2 * track * size
        total = sum(width(t, f, size, track) + gap for t, _ in parts) - gap
        if anchor == "end":
            x -= total
        elif anchor == "middle":
            x -= total / 2
        for t, colour in parts:
            x += self.text(x, y, t, f, size, colour, track=track) + gap
        return total

    def label_tag(self, x: float, y: float, s: str, colour: str, size: float = 16,
                  fill: str = FG2, anchor: str = "start") -> float:
        """The site's 'team tag': a small square, then tracked uppercase mono."""
        sq = round(size * 0.5)
        w = width(s, "mono", size, 0.12)
        if anchor == "end":
            x -= w + sq + 10
        self.add(f'<rect x="{x:.1f}" y="{y - sq - size * 0.09:.1f}" width="{sq}" height="{sq}" fill="{colour}"/>')
        self.text(x + sq + 10, y, s, "mono", size, fill, track=0.12)
        return w + sq + 10

    def render(self) -> str:
        style = f"<style>{self.css}{REDUCED}</style>" if self.css else ""
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}" height="{self.h}" role="img" aria-label="{self.label}">'
                f"<title>{self.label}</title>{self.head}{style}{defs}{''.join(self.body)}</svg>\n")

    def save(self, name: str):
        """Write to assets/, or assets/<lang>/ for a translated build."""
        folder = ROOT / "assets" if _lang == "en" else ROOT / "assets" / _lang
        folder.mkdir(parents=True, exist_ok=True)
        out = folder / name
        out.write_text(self.render(), encoding="utf-8")
        print(f"{str(out.relative_to(ROOT)):34s} {out.stat().st_size / 1024:6.1f} kB")


def mark(svg: Svg, x: float, y: float, s: float):
    """The site's mark: one tile, half red team, half blue team."""
    svg.add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{BLUE}"/>'
            f'<path d="M{x} {y}h{s}L{x} {y + s}z" fill="{RED}"/>')


def arrow(svg: Svg, x: float, y: float, size: float, colour: str, direction: str = "ne", sw: float = 2):
    """A small line arrow. direction: ne (external link), e, s."""
    a = size
    paths = {
        "ne": f"M{x} {y + a}L{x + a} {y}M{x + a * .3} {y}H{x + a}V{y + a * .7}",
        "e": f"M{x} {y + a / 2}H{x + a}M{x + a * .6} {y + a * .1}L{x + a} {y + a / 2}L{x + a * .6} {y + a * .9}",
        "s": f"M{x + a / 2} {y}V{y + a}M{x + a * .1} {y + a * .6}L{x + a / 2} {y + a}L{x + a * .9} {y + a * .6}",
    }
    svg.add(f'<path d="{paths[direction]}" fill="none" stroke="{colour}" stroke-width="{sw}" '
            f'stroke-linecap="square"/>')
