"""E4, Chapter 5, the opening and Sections 5.1 and 5.2: a black stone with its numbers, main and trace elements, coefficients of minerals and of a whole rock."""

import math

# names
from _e4_ppm import (ARTH, BACK, BASALT, BLUE, DARK, DIOP, FILL, FULL, GREY, LINE, MAIN, MELT, OLIV, PLAG, PULL, PYROX, ROCK, W, _rows, arrow, bulk, card, figure, grain, grid, mark, page, panel,
                     rect, rich, says, soft, tint, words)
# end


def stone(c, x, y, s, seed=3, colour=DARK, share=0.25, specks=26):
    """A black stone with small pale grains, around (x, y)."""
    pts = [(-1.0, -0.35), (-0.75, 0.42), (-0.1, 0.72), (0.62, 0.6), (1.02, 0.05), (0.72, -0.55), (-0.2, -0.7)]
    c.path(soft([(x + s * u, y + s * v) for u, v in pts], closed=True, times=2), closed=True, color="ink", width=1.6, fill=tint(colour, share), layer=FILL)
    v = seed
    for _ in range(specks):
        v = (v * 7919 + 104729) % 1000003
        a, r = 2 * math.pi * (v % 1000) / 1000, 0.55 * math.sqrt((v // 1000) / 1000)
        px, py = x + s * r * 1.35 * math.cos(a), y + s * r * math.sin(a)
        c.circle((px, py), 0.035 * s, fill=tint(colour, 0.75), color=None, width=0, layer=MAIN)


@figure("e4-05-opening-black-stone-with-numbers", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A black stone on the left. An arrow leads to a sheet with seven numbers in milligrams for one kilogram: lanthanum 9.8, cerium 22.6, neodymium 13.4, samarium 3.37, europium 1.19, ytterbium 2.45, lutetium 0.42. Cerium and ytterbium are marked.")
def opening(c):
    page(c, FULL, 2.7)
    stone(c, 3.0, 3.6, 2.3)
    words(c, 3.0, 1.2, "basalt 558-29-1")
    arrow(c, 5.7, 3.6, 7.0, 3.6)
    names = {"La": "lanthanum", "Ce": "cerium", "Nd": "neodymium", "Sm": "samarium", "Eu": "europium", "Yb": "ytterbium", "Lu": "lutetium"}
    row = BASALT["558-29-1"]
    rows = [("element", "mg in 1 kg")] + [(n, f"{row[s]:g}") for s, n in names.items()]
    grid(c, 7.4, 6.5, (3.0, 2.3), rows, height=0.66, fills={(2, 0): tint(MELT, 0.75), (2, 1): tint(MELT, 0.75), (6, 0): tint(MELT, 0.75), (6, 1): tint(MELT, 0.75)})
    says(c, W - 0.2, 0.45, "measured, the stone is drawn")


@figure("e4-05-three-views-guest-in-the-melt", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a black stone. The model: green and brown crystals with a film of orange melt between them, and most of the red guests are in the melt. In signs: D is the content of the crystal over the content of the melt.")
def views(c):
    page(c, FULL, 2.3)
    w = (W - 0.8) / 3
    xs = [0.2 + k * (w + 0.2) for k in range(3)]
    for x, t in zip(xs, ("what you see", "in the model", "in signs")):
        panel(c, x, 0.2, x + w, 5.6, t)
    stone(c, xs[0] + w / 2, 2.8, 1.65)
    x = xs[1]
    rect(c, x + 0.3, 0.55, x + w - 0.3, 4.75, colour=MELT, width=1.0, fill=tint(MELT, 0.72), layer=BACK)
    for u, v, r, col, a in ((1.15, 3.85, 0.72, OLIV, 0.2), (2.95, 3.75, 0.8, PYROX, 1.0), (1.2, 1.55, 0.78, PYROX, 2.0), (3.05, 1.6, 0.8, OLIV, 0.6)):
        grain(c, x + u, v, r, col, turn=a)
    for u, v in ((2.05, 4.35), (2.05, 3.55), (0.65, 2.72), (1.35, 2.65), (2.0, 2.68), (2.75, 2.7), (3.5, 2.62), (2.1, 1.9), (2.1, 0.95), (3.05, 1.45)):
        c.circle((x + u, v), 0.12, fill="#BE123C", color=None, width=0, layer=MAIN)
    x = xs[2] + w / 2
    words(c, x, 3.4, r"$D = \dfrac{C_\mathrm{crystal}}{C_\mathrm{melt}}$")
    words(c, x, 1.7, ["one of ten guests", "sits in a crystal,", "nine are in the melt"], line=0.45)


@figure("e4-05-main-minor-trace", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Nineteen elements of the crust on a line of powers of ten from one part in a billion to all. Oxygen, silicon, aluminium, iron, calcium, sodium, magnesium and potassium stand at the right. Titanium is a minor element. Barium, strontium, chromium, rubidium, nickel, cerium, copper, lead, silver and gold are traces.")
def classes(c):
    page(c, FULL, 2.6)
    crust = {r["symbol"]: float(r["crust_ppm"]) for r in _rows("crust-and-chondrite.csv", "crust-and-chondrite") if r["crust_ppm"]}
    crust["Ce"] = 60.0
    x0, x1, y = 0.8, W - 0.7, 2.2

    def px(v):
        return x0 + (x1 - x0) * (math.log10(v) + 3) / 9

    for lo, hi, name, colour in ((1e-3, 1e3, "trace", MELT), (1e3, 1e4, "minor", GREY), (1e4, 1e6, "main", PLAG)):
        rect(c, px(lo), 1.55, px(hi), 5.6, colour=None, width=0, fill=tint(colour, 0.86), layer=FILL)
        words(c, (px(lo) + px(hi)) / 2, 6.0, name, colour=colour)
    c.path([(x0, 1.55), (x1 + 0.25, 1.55)], width=1.0)
    for p, t in ((-3, "0.001"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, r"1\,\%"), (5, r"10\,\%"), (6, "all")):
        c.segment((px(10**p), 1.45), (px(10**p), 1.55), width=0.8)
        words(c, px(10**p), 1.17, t)
    high = {"O": 2.2, "Si": 3.0, "Al": 2.2, "Fe": 3.0, "Ca": 3.8, "Na": 4.6, "Mg": 5.2, "K": 3.0, "Ti": 2.2, "Ba": 2.2, "Sr": 3.0, "Cr": 5.25, "Rb": 2.2, "Ni": 3.4, "Ce": 4.4, "Cu": 3.4, "Pb": 2.2, "Ag": 2.2, "Au": 2.2}
    assert len(high) == 19 and 1e8 < crust["O"] / crust["Au"] < 2e8
    for s, h in high.items():
        x = px(crust[s])
        c.segment((x, 1.55), (x, h - 0.2), color="light", width=0.8)
        c.circle((x, 1.55), 0.06, fill=LINE, color=None, width=0, layer=MAIN)
        words(c, x + {"Cu": -0.2, "Ni": 0.22, "Na": 0.3}.get(s, 0), h, s, gap=0)
    words(c, x0, 0.5, "ppm in the crust", pos="right", colour="mutedtext")
    says(c, W - 0.2, 0.5, "measured, collected by Taylor in 1964")


@figure("e4-05-check-is-it-a-trace", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table of four elements in four rocks. Potassium, 14 percent, in a rock of potassium feldspar. Potassium, 300 ppm, in a rock of olivine and pyroxene. Zirconium, 200 ppm, in a granite with small crystals of zircon. Cerium, 23 ppm, in a basalt. The last column is empty.")
def is_it(c):
    page(c, FULL, 1.75)
    rows = [("element", "content", "in which rock?", "a trace?"), ("potassium", r"14\,\%", "potassium feldspar, nothing else", None), ("potassium", "300 ppm", "olivine and pyroxene", None),
            ("zirconium", "200 ppm", "granite with crystals of zircon", None), ("cerium", "23 ppm", "basalt", None)]
    grid(c, 0.3, 4.2, (2.4, 2.1, 5.9, 2.4), rows, height=0.66, left=(0, 2))
    says(c, W - 0.2, 0.4, "invented rocks")


@figure("e4-05-a-dye-in-the-melt", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two rocks with the same fifty red dots. In the left one a tenth of the rock is melt, and the dots are spread in it: 5 ppm. In the right one a hundredth is melt, and the same dots are crowded in it: 50 ppm.")
def dye(c):
    page(c, FULL, 2.7)
    for x0, f, ppm in ((0.4, 0.10, "5 ppm"), (7.0, 0.01, "50 ppm")):
        w, y0, h = 4.4, 1.6, 4.3
        rect(c, x0, y0, x0 + w, y0 + h, colour="ink", width=1.2, fill=tint(OLIV, 0.75), layer=FILL)
        top = h * f
        rect(c, x0, y0 + h - top, x0 + w, y0 + h, colour=MELT, width=0.8, fill=tint(MELT, 0.55))
        n = 50
        v = 11
        for k in range(n):
            v = (v * 7919 + 104729) % 1000003
            px = x0 + 0.1 + (w - 0.2) * (k + 0.5) / n
            py = y0 + h - top * (0.15 + 0.7 * (v % 1000) / 1000) if f > 0.05 else y0 + h - top / 2
            c.circle((px, py), 0.045, fill="#BE123C", color=None, width=0, layer=MAIN)
        words(c, x0 + w / 2, y0 + 1.9, ["crystals:", "no guest at all"], line=0.45)
        words(c, x0 + w / 2, 1.2, f"melt: {'a tenth' if f > 0.05 else 'a hundredth'} of the rock")
        words(c, x0 + w + 0.15, y0 + h - top / 2, ppm, pos="right", colour=MELT)
    assert abs(0.5 * rich(0.10, 0) - 5) < 1e-9 and abs(0.5 * rich(0.01, 0) - 50) < 1e-9
    says(c, W - 0.2, 0.45, "invented: both rocks had 0.5 ppm")


@figure("e4-05-crystal-over-melt", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Bars on a scale of powers of ten from 0.001 to 1 for cerium, europium and ytterbium in olivine, orthopyroxene, diopside and plagioclase. Olivine lies lowest, near 0.007. Ytterbium in orthopyroxene is high with 0.34. Europium in plagioclase is 0.34, higher than cerium with 0.12.")
def bars(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 3.0, W - 0.6, 1.4, 6.9
    rows = {(r["element"], r["mineral"]): (float(r["low"]), float(r["high"])) for r in _rows("low-and-high.csv", "partition-arth")}

    def px(v):
        return x0 + (x1 - x0) * (math.log10(v) + 3) / 3

    for p, t in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1")):
        c.segment((px(10**p), y0), (px(10**p), y1), color="light", width=0.8)
        words(c, px(10**p), y0 - 0.32, t)
    c.path([(x0, y1), (x0, y0), (x1 + 0.2, y0)], width=1.0)
    y = y1 - 0.25
    for j, (m, colour) in enumerate((("olivine", OLIV), ("orthopyroxene", PYROX), ("diopside", DIOP), ("plagioclase", PLAG))):
        words(c, x0 - 0.75, y - 0.42, m, pos="left", colour=colour)
        for e in ("Ce", "Eu", "Yb"):
            lo, hi = rows[e, m]
            words(c, x0 - 0.15, y, e, pos="left")
            rect(c, px(lo), y - 0.12, px(hi), y + 0.12, colour=colour, width=0.8, fill=tint(colour, 0.6), layer=FILL)
            assert lo < ARTH[e][j] < hi
            mark(c, px(ARTH[e][j]), y, "ink")
            y -= 0.42
        y -= 0.12
    assert abs(rows["Yb", "plagioclase"][1] / rows["Yb", "plagioclase"][0] - 50) < 1
    words(c, x0, 0.5, "partition coefficient, crystal over melt", pos="right", colour="mutedtext")
    says(c, W - 0.2, 0.5, "measured pairs")


@figure("e4-05-weights-of-the-minerals", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two long bars, each divided into three parts. In the rock olivine has 57 percent, orthopyroxene 28 and diopside 15. In the coefficient of ytterbium olivine has 6 percent, orthopyroxene 75 and diopside 19.")
def weights(c):
    page(c, FULL, 2.2)
    parts = [x * d for x, d in zip(ROCK, ARTH["Yb"])][:3]
    total = bulk("Yb")
    x0, x1 = 0.5, W - 0.5
    for y, shares, title in ((3.6, ROCK[:3], "shares of the rock"), (1.35, [p / total for p in parts], r"shares of $D$ for ytterbium")):
        words(c, x0, y + 1.15, title, pos="right", gap=0)
        x = x0
        for s, name, colour in zip(shares, ("olivine", "orthopyroxene", "diopside"), (OLIV, PYROX, DIOP)):
            w = s * (x1 - x0)
            rect(c, x, y, x + w, y + 0.85, colour=colour, width=1.0, fill=tint(colour, 0.6), layer=FILL)
            if w > 1.5:
                words(c, x + w / 2, y + 0.42, [name, f"{100 * s:.0f}" + r"\,\%"])
            else:
                words(c, x + w / 2, y + 0.42, f"{100 * s:.0f}" + r"\,\%", gap=0)
            x += w
    assert [round(100 * p / total) for p in parts] == [6, 75, 19]
    words(c, x0, 0.95, "olivine", pos="right", gap=0, colour=OLIV)
    says(c, W - 0.2, 0.4, "computed from measured coefficients")


@figure("e4-05-check-who-stays", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="Two bars of minerals. The first rock has 57 percent olivine, 28 orthopyroxene and 15 diopside. The second has 60 percent plagioclase, 30 diopside and 10 olivine. Beside each stands D of strontium equals, and a blank.")
def who(c):
    page(c, FULL, 1.7)
    x0, x1 = 0.4, 9.3
    for y, shares in ((2.7, ((57, "olivine", OLIV), (28, "orthopyr.", PYROX), (15, "di.", DIOP))), (1.1, ((60, "plagioclase", PLAG), (30, "diopside", DIOP), (10, "ol.", OLIV)))):
        x = x0
        for s, name, colour in shares:
            w = s / 100 * (x1 - x0)
            rect(c, x, y, x + w, y + 1.1, colour=colour, width=1.0, fill=tint(colour, 0.6), layer=FILL)
            words(c, x + w / 2, y + 0.55, [name, f"{s}" + r"\,\%"], gap=0)
            x += w
        words(c, x1 + 0.25, y + 0.55, r"$D_\mathrm{Sr} =$", pos="right")
        c.segment((x1 + 2.0, y + 0.35), (W - 0.5, y + 0.35), color=LINE, width=1.0)
    says(c, W - 0.2, 0.4, "our two rocks")
