#!/usr/bin/env python3
"""Generate the animated profile banner (assets/hero-*.svg).

The figure is computed, not drawn: the 240 roots of E8 projected onto the
Coxeter plane, plus the 6,720 pairs of nearest neighbours. The Coxeter element
has order 30, so a 12 degree turn maps the figure to itself and the rotation
loops without a seam. Text is outlined (Latin Modern) because SVGs shown on
GitHub cannot load fonts.

    python3 tools/make_hero.py      # needs numpy, fonttools, Latin Modern
"""
import itertools, subprocess
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = Path(__file__).resolve().parent.parent / "assets"
THEMES = {
    "dark":  dict(ink="#e8ebf0", dim="#929cab", accent="#ffb454", edge="#6f8fd6",
                  rings=["#ffd9a0", "#ffc878", "#ffb454", "#ff9d4d", "#f9844f", "#ee6c57", "#dc5a66", "#c44d78"], eo=.20),
    "light": dict(ink="#1c2330", dim="#5a6474", accent="#b34700", edge="#3f5fae",
                  rings=["#e08a00", "#d67600", "#cb6200", "#c04f0c", "#b23f22", "#a03138", "#8c284c", "#77225c"], eo=.20),
}


def e8():
    R = []
    for i, j in itertools.combinations(range(8), 2):
        for a, b in itertools.product((1, -1), repeat=2):
            v = np.zeros(8); v[i], v[j] = a, b; R.append(v)
    R += [np.array(s) / 2 for s in itertools.product((1, -1), repeat=8) if np.prod(s) == 1]
    R = np.array(R)
    # simple roots: positive roots (generic functional) that are not a sum of two others
    f = np.array([1, .1, .03, .007, .002, .0005, .0001, .00003]) + np.arange(8) * 1e-6
    pos = [r for r in R if r @ f > 0]
    keys = {tuple(np.round(p * 2).astype(int)) for p in pos}
    simple = [p for p in pos
              if not any(tuple(np.round((p - q) * 2).astype(int)) in keys for q in pos)]
    assert len(R) == 240 and len(simple) == 8
    C = np.eye(8)
    for s in simple:
        C = C @ (np.eye(8) - np.outer(s, s))
    w, V = np.linalg.eig(C)
    z = V[:, np.argmin(abs(w - np.exp(2j * np.pi / 30)))]
    p = R @ np.conj(z)
    p /= abs(p).max()
    perm = [int(np.argmin(((R - C @ r) ** 2).sum(1))) for r in R]
    # orientation of the projected Coxeter action must be a +/-12 degree turn
    assert np.allclose(abs(np.angle(p[perm] / p)), 2 * np.pi / 30)
    G = R @ R.T
    E = {(i, j) for i in range(240) for j in range(i + 1, 240) if abs(G[i, j] - 1) < 1e-9}
    assert len(E) == 6720
    orbits = []
    while E:
        e = min(E); orb = set()
        for _ in range(30):
            orb.add(tuple(sorted(e))); e = (perm[e[0]], perm[e[1]])
        E -= orb
        orbits.append((min(orb), len(orb)))
    return p, orbits


class Face:
    def __init__(self, name, fallback=None):
        self.fallback = fallback
        p = subprocess.check_output(["kpsewhich", name], text=True).strip()
        self.f = TTFont(p); self.cm = self.f.getBestCmap(); self.gs = self.f.getGlyphSet()
        self.u = self.f["head"].unitsPerEm

    def run(self, s, x, y, size, track=0):
        k = size / self.u; d = []
        for ch in s:
            if ord(ch) not in self.cm:      # e.g. the <= sign is missing from LM Mono
                path, x = self.fallback.run(ch, x, y, size)
                d.append(path); continue
            g = self.gs[self.cm[ord(ch)]]
            pen = SVGPathPen(self.gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            d.append(pen.getCommands()); x += g.width * k + track
        return "".join(d), x


def hero(theme, wide, p, orbits, F):
    c = THEMES[theme]
    if wide:
        W, H, cx, cy, R = 1200, 440, 968, 220, 206
        x0, ys = 12, dict(name=138, role=186, code=272)
        fs = dict(name=82, role=27, code=24, lh=37)
    else:
        W, H, cx, cy, R = 720, 1060, 360, 340, 322
        x0, ys = 14, dict(name=770, role=824, code=940)
        fs = dict(name=92, role=33, code=27, lh=41)
    P = p * R
    rad = np.round(abs(p), 5)
    levels = sorted(set(rad)); assert len(levels) == 8
    o = []

    # edges: 8 shells ordered by length; each stores one 12 degree sector, reused 30 times
    orbs = sorted(orbits, key=lambda t: abs(P[t[0][0]] - P[t[0][1]]))
    shells = [s for s in np.array_split(np.arange(len(orbs)), 8)]
    defs, edges = [], []
    for k, idx in enumerate(shells):
        full, half = "", ""
        for i in idx:
            (a, b), n = orbs[i]
            s = f"M{P[a].real:.1f} {P[a].imag:.1f}L{P[b].real:.1f} {P[b].imag:.1f}"
            if n == 30: full += s
            else: half += s
        d = full + half
        defs.append(f'<path id="s{k}" pathLength="1" d="{d}"/>')
        uses = "".join(f'<use href="#s{k}" transform="rotate({12*t})"/>' for t in range(30))
        edges.append(f'<g class="e" style="--k:{k}">{uses}</g>')
    dots = []
    for k, lv in enumerate(levels):
        pts = P[rad == lv]; assert len(pts) == 30
        pts = sorted(pts, key=lambda z: np.angle(z))
        r = (2.6 + .32 * k) * R / 206
        dots.append(f'<g class="r" style="--k:{k}" fill="{c["rings"][k]}">' +
                    "".join(f'<circle cx="{z.real:.1f}" cy="{z.imag:.1f}" r="{r:.1f}"/>' for z in pts) + "</g>")

    d, _ = F["name"].run("Romain Kocupyr", x0 - 3, ys["name"], fs["name"], -.5)
    o.append(f'<path class="n" fill="{c["ink"]}" d="{d}"/>')
    role = (["Formal mathematics, quantum information, verified AI"] if wide else
            ["Formal mathematics,", "quantum information, verified AI"])
    for i, line in enumerate(role):
        d, end = F["role"].run(line, x0, ys["role"] + i * fs["role"] * 1.25, fs["role"])
        assert end < (cx - R if wide else W), "tagline overflows"
        o.append(f'<path class="n n2" fill="{c["dim"]}" d="{d}"/>')

    # the statement exactly as checked in spherical-kissing-lean4
    code = [[("theorem", "accent"), (" tau8 {C : Finset (E 8)}", "ink")],
            [("    (h : IsSphericalCode 8 (1/2) C) :", "ink")],
            [("    C.card ", "ink"), ("≤ 240", "hit")]]
    t, clips = 1.6, []
    for i, line in enumerate(code):
        x, y = x0, ys["code"] + i * fs["lh"]; out = ""
        for s, col in line:
            path, x = F["code"].run(s, x, y, fs["code"])
            cls = ' class="hit"' if col == "hit" else ""
            out += f'<path{cls} fill="{c["accent" if col == "hit" else col]}" d="{path}"/>'
        n = sum(len(s) for s, _ in line); dur = n * .035
        w = x - x0 + 6
        clips.append(f'<clipPath id="c{i}"><rect class="t" x="{x0-3}" y="{y-fs["lh"]*.8:.0f}" width="{w:.0f}" height="{fs["lh"]*1.1:.0f}" '
                     f'style="animation-duration:{dur:.2f}s;animation-delay:{t:.2f}s;animation-timing-function:steps({n},end)"/></clipPath>')
        o.append(f'<g clip-path="url(#c{i})">{out}</g>'); t += dur + .12
    ty = ys["code"] + 2 * fs["lh"]
    d, _ = F["role"].run("Checked in Lean 4.", x + fs["code"], ty, fs["role"] * .9)
    o.append(f'<path class="q" fill="{c["dim"]}" d="{d}"/>')

    css = f"""
.e{{fill:none;stroke:{c['edge']};stroke-width:{.7*R/206:.2f};opacity:{c['eo']};animation:w 16s calc(5s + var(--k)*2s) infinite}}
#sp{{animation:s 24s linear infinite}}
.r{{animation:r .7s calc(.15s + var(--k)*.13s) cubic-bezier(.2,.8,.2,1) backwards}}
.ed{{animation:f 2.6s 1.1s ease-out backwards}}
.n{{animation:u .9s .1s cubic-bezier(.2,.8,.2,1) backwards}}.n2{{animation-delay:.35s}}
.t{{animation:t 1s backwards;transform-origin:{x0-3}px 0}}
.q{{animation:f .8s {t+.3:.2f}s backwards}}
@keyframes s{{to{{transform:rotate(12deg)}}}}
@keyframes r{{from{{opacity:0;transform:scale(.35) rotate(-24deg)}}}}
@keyframes f{{from{{opacity:0}}}}
@keyframes u{{from{{opacity:0;transform:translateY(14px)}}}}
@keyframes t{{from{{transform:scaleX(0)}}}}
@keyframes w{{0%,30%,100%{{opacity:{c['eo']}}}10%{{opacity:{min(c['eo']*3.4,.75):.2f}}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}"""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ti de">'
           f'<title id="ti">Romain Kocupyr: formal mathematics, quantum information, verified AI</title>'
           f'<desc id="de">The 240 roots of E8 in the Coxeter plane, next to the Lean theorem tau8: C.card ≤ 240.</desc>'
           f'<style>{css}</style><defs>{"".join(defs)}{"".join(clips)}</defs>'
           f'<g transform="translate({cx} {cy})"><g id="sp"><g class="ed">{"".join(edges)}</g>{"".join(dots)}</g></g>'
           f'{"".join(o)}</svg>')
    f = OUT / f"hero-{'wide' if wide else 'narrow'}-{theme}.svg"
    f.write_text(svg); print(f.name, f"{len(svg.encode())/1024:.0f} KB")


if __name__ == "__main__":
    p, orbits = e8()
    print(len(orbits), "edge orbits")
    F = dict(name=Face("lmroman17-regular.otf"), role=Face("lmroman12-italic.otf"), code=Face("lmmono10-regular.otf", Face("latinmodern-math.otf")))
    for th in THEMES:
        for wide in (True, False):
            hero(th, wide, p, orbits, F)
