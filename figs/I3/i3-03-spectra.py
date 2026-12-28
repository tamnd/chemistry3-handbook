"""I3, Chapter 3: spectra with more than one band, for Section 5, the lab, the summary and the problems. fig:cbo-seven, fig:cbo-still-fac,
fig:cbo-check-fac, fig:cbo-cards, fig:cbo-summary, fig:cbo-problem-unknown, fig:cbo-problem-mixture, fig:cbo-answer-unknown.

Measured places come from data/I3/carbonyl-bands, computed ones from data/I3/f7-band-counts. All widths are ours."""

from _i3 import METAL, OTHER, SHORE, bold, ce, page, panel, say
from _i3_03 import CIS, FAC, MER, THREE, Ruler, rows
from _i3_octa import CIS as SWINGS
from _i3_octa import SHAPE, octa, total
from chb.figlib import FULL, figure

LINES = [(r["shape"], r["stiffer_across_from_co"], float(r["band_per_cm"]), float(r["strength_infrared"])) for r in rows("f7-band-counts", "lines.csv")]
SULFOXIDE = [(1890, 1), (1750, 1), (1724, 1)]


def grid(c, r, ticks, y0, y1):
    for t in ticks:
        c.segment((r.at(t), y0), (r.at(t), y1), color="#E2E8F0", width=0.7)


@figure("i3-03-fac-in-the-real-world", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="Seven spectra one below the other, each with two bands, the lower one twice as strong. From the top: PF3 2090 and 2055, PCl3 2040 and 1991, P(OCH3)3 1977 and 1888, "
            "PPh3 1934 and 1835, CH3CN 1915 and 1783, dien 1898 and 1758, pyridine 1888 and 1746. Both bands move to lower numbers and apart.")
def seven(c):
    page(c, FULL, 3.55)
    r = Ruler(c, 2.3, 13.1, 2130, 1700, 0.95)
    r.axis(range(2100, 1690, -100))
    grid(c, r, range(2100, 1690, -50), 0.95, 8.7)
    say(c, 0.2, 8.75, "neighbour L", pos="right", size="small")
    for k, row in enumerate(THREE):
        y = 7.62 - 1.1 * k
        a, b = float(row["high_band"]), float(row["low_band"])
        r.hills([(a, 1), (b, 2)], 0.88, y=y, half=5, top=2.05)
        c.segment((2.3, y), (13.1, y), color="ink", width=0.7)
        name = next(v for v in row.values() if v)
        name = row.get("neighbour") or row.get("ligand") or name
        say(c, 2.1, y + 0.3, ce(name) if any(ch.isdigit() for ch in name) or name.startswith("P") else name, pos="left")
        say(c, r.at(a) - 0.22, y + 0.42, f"{a:.0f}", pos="left", size="small")
        say(c, r.at(b) + 0.25, y + 0.55, f"{b:.0f}", pos="right", size="small")


@figure("i3-03-three-bands-and-still-fac", size=(FULL, 1.95), aspect="auto", kind="spectrum",
        alt="A spectrum with three strong bands at 1890, 1750 and 1724. The gap between the first and the second is 140, the gap between the second and the third is 26.")
def still_fac(c):
    page(c, FULL, 1.95)
    r = Ruler(c, 0.6, 13.0, 1950, 1680, 0.95)
    r.axis(range(1950, 1690, -50))
    top = r.hills(SULFOXIDE, 2.3, half=6)
    for p, _ in SULFOXIDE:
        say(c, r.at(p), top(p) + 0.28, bold(str(p)))
    for a, b, words in ((1890, 1750, "gap 140"), (1750, 1724, "26")):
        x0, x1, y = r.at(a), r.at(b), 4.25
        c.segment((x0, 3.85), (x0, y + 0.12), color=SHORE, width=0.9)
        c.segment((x1, 3.85), (x1, y + 0.12), color=SHORE, width=0.9)
        c.arrow(((x0 + x1) / 2, y), (x0, y), color=OTHER, width=1.3)
        c.arrow(((x0 + x1) / 2, y), (x1, y), color=OTHER, width=1.3)
        say(c, (x0 + x1) / 2, y + 0.33, words)


@figure("i3-03-check-fac-or-mer", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Two spectra. P has a band at 1888 and one at 1746, which is twice as high. Q has a low band at 1987 and one high, broad hill round 1840.")
def check_fac(c):
    page(c, FULL, 2.3)
    r = Ruler(c, 1.3, 13.0, 2050, 1700, 0.95)
    r.axis(range(2000, 1690, -50))
    grid(c, r, range(2050, 1690, -50), 0.95, 5.6)
    mer = [(p, s) for n, share, p, s in LINES if n.startswith("mer") and share == "4 %"]
    for y, words, hills in ((3.45, "P", [(1888, 1), (1746, 2)]), (1.05, "Q", mer)):
        top = r.hills(hills, 1.8, y=y, half=7)
        c.segment((1.3, y), (13.0, y), color="ink", width=0.7)
        say(c, 0.9, y + 0.5, bold(words))
        for p in (1888, 1746) if words == "P" else (1987, 1840):
            say(c, r.at(p) + 0.32, top(p) - 0.05 if words == "P" or p < 1900 else top(p) + 0.28, f"{p}", pos="right", size="small")


@figure("i3-03-cards-of-the-milestone", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Above, five octahedra with filled corners for carbon monoxide and open ones for L, with an empty line for the number of bands: all six, trans, cis, fac, mer. Below, four "
            "cards. A one band at 2000. B 1934 and 1835, the second twice as high. C computed, 1972 low, 1848 and 1820. D 1890, 1750 and 1724, all high.")
def cards(c):
    page(c, FULL, 3.6)
    panel(c, 0.1, 5.45, 13.36, 9.02)
    for k, shape in enumerate(("all six", "trans", "cis", "fac", "mer")):
        x = 1.45 + 2.64 * k
        octa(c, (x, 7.85), 0.72, sides=SHAPE[shape], r=0.17)
        say(c, x, 6.45, r"name \underline{\hspace{1.1cm}}", size="small")
        say(c, x, 5.88, r"bands \underline{\hspace{1.0cm}}", size="small")
    for k, (letter, hills) in enumerate((("A", [(2000, 1)]), ("B", FAC), ("C", MER), ("D", SULFOXIDE))):
        x0, y0 = 0.1 + 6.73 * (k % 2), 2.78 - 2.66 * (k // 2)
        panel(c, x0, y0, x0 + 6.53, y0 + 2.55)
        say(c, x0 + 0.35, y0 + 2.2, bold(letter))
        r = Ruler(c, x0 + 0.25, x0 + 6.28, 2050, 1660, y0 + 0.55)
        r.axis((2000, 1900, 1800, 1700), "", size="small")
        top = r.hills(hills, 1.25, half=5)
        for p, _ in hills:
            left = (letter, p) in (("C", 1848), ("D", 1750))
            say(c, r.at(p) + (-0.17 if left else 0.17), top(p) - 0.08 if p != 1972 else top(p) + 0.28, f"{p}", pos="left" if left else "right", size="small")
        if letter == "C":
            say(c, x0 + 0.65, y0 + 2.2, "computed", pos="right", size="small")


@figure("i3-03-summary-what-a-band-says", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four panels. Place: how much carbon monoxide has taken. Number: which shapes are possible. Strength: the angle, and whether a high band is weak. Width: the "
            "surroundings, for in a solid a band can split.")
def summary(c):
    page(c, FULL, 2.35)
    w = 3.25
    data = (("place", [(1950, 1)], ["how much carbon", "monoxide has taken"], None), ("number", [(1960, 1), (1870, 1), (1800, 1)], ["which shapes", "are possible"], None),
            ("strength", [(1940, 1), (1830, 2)], ["the angle, and which", "shape fits better"], None), ("width", [(1880, 1)], ["the surroundings:", "split in a solid"], [(1896, 1), (1864, 1)]))
    for k, (title, hills, words, dashed) in enumerate(data):
        x0 = 0.1 + k * (w + 0.087)
        panel(c, x0, 0.12, x0 + w, 5.85, title)
        r = Ruler(c, x0 + 0.2, x0 + w - 0.2, 2050, 1720, 2.3)
        if title == "place":
            r.hills([(1820, 1)], 1.9, half=9, hue=SHORE, dash="dashed", fill=0)
        r.hills(hills, 1.9, half=9 if title != "width" else 30)
        if dashed:
            r.hills(dashed, 1.9, half=9, hue=OTHER, fill=0, dash="dashed")
        c.segment((r.x0, 2.3), (r.x1, 2.3), color="ink", width=0.9)
        if title == "place":
            c.arrow((r.at(1935), 4.55), (r.at(1825), 4.55), color=OTHER, width=1.5)
            say(c, r.at(1880), 4.9, "takes more", size="small")
        if title == "number":
            for j, (p, _) in enumerate(hills):
                say(c, r.at(p), 4.6, f"{j + 1}", size="small")
        if title == "strength":
            for p, s in hills:
                say(c, r.at(p), 2.3 + 0.95 * s + 0.32, f"{s}", size="small")
        for j, line in enumerate(words):
            say(c, x0 + w / 2, 1.5 - 0.5 * j, line, size="small")


@figure("i3-03-problem-unknown-carbonyl", size=(FULL, 1.8), aspect="auto", kind="spectrum",
        alt="A computed spectrum with four bands: 1995 weak, 1856, 1835 and 1820 the strongest.")
def unknown(c):
    page(c, FULL, 1.8)
    r = Ruler(c, 0.6, 13.0, 2030, 1780, 0.95)
    r.axis(range(2000, 1790, -50))
    top = r.hills(CIS, 2.6, half=3.2)
    for p, _ in CIS:
        say(c, r.at(p), top(p) + 0.28, f"{p}")
    say(c, 0.7, 4.1, "computed", pos="right", size="small")


@figure("i3-03-problem-mixture", size=(FULL, 2.0), aspect="auto", kind="spectrum",
        alt="A computed spectrum of a mixture with a small band at 1972, a larger one at 1934 and a high hill between 1848 and 1820. Dashed marks stand at 1972, 1934, 1848, 1835 "
            "and 1820.")
def mixture(c):
    page(c, FULL, 2.0)
    r = Ruler(c, 0.6, 13.0, 2010, 1780, 0.95)
    r.axis(range(2000, 1790, -50))
    hills = [(p, 0.6 * s) for p, s in FAC] + [(p, 0.4 * s) for p, s in MER]
    top = r.hills(hills, 2.5, half=5)
    for p, s in hills:
        y = 3.72 if p < 1900 else top(p) + 0.12
        c.segment((r.at(p), 0.95), (r.at(p), y), color=METAL, width=0.9, dash="dashed")
        say(c, r.at(p) + {1848: -0.12, 1820: 0.12}.get(p, 0), y + 0.24, f"{p}", size="small")
        if p > 1900:
            say(c, r.at(p), y + 0.68, bold(f"{s:.3f}" if s < 0.1 else f"{s:.2f}"), size="small")
    say(c, 0.7, 4.7, "computed, strengths in bold", pos="right", size="small")


@figure("i3-03-answer-unknown-carbonyl", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="The cis shape with four filled corners and two open ones side by side. Beside it the four patterns with arrows: 1995 strength 0.32, 1856 strength 0.68, 1835 strength 1, "
            "1820 strength 2.")
def answer(c):
    page(c, FULL, 2.1)
    panel(c, 0.1, 0.12, 3.3, 5.22, r"\textit{cis}")
    octa(c, (1.7, 2.95), 0.95, sides=SHAPE["cis"], r=0.2, metal=0.26)
    say(c, 1.7, 1.15, "filled: CO", size="small")
    say(c, 1.7, 0.65, "open: L", size="small")
    panel(c, 3.42, 0.12, 13.36, 5.22, "four patterns, four bands")
    for k, (band, strength, swing) in enumerate(SWINGS):
        x = 4.72 + 2.44 * k
        octa(c, (x, 3.15), 0.55, swing, SHAPE["cis"], r=0.12, long=0.5, metal=0.15)
        total(c, (x + 0.75, 2.2), swing, 0.6, width=1.8)
        say(c, x, 1.15, bold(str(band)))
        say(c, x, 0.6, f"strength {strength:g}", size="small")
