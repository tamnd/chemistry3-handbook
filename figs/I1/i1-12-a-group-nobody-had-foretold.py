"""I1, Chapter 12, the opening and Section 1: a missing gas, a missing column, and the places for both."""

import math

from _i1_12 import GASES, GOLD, MARK, TONE, UP, WRONG, card, disc, page, say

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


@figure("i1-12-opening-page-of-1960", size=(FULL, 2.7), kind="drawing",
        alt="Left, a page of an old school book with the title The inert gases, the six symbols He, Ne, Ar, Kr, Xe and Rn in a "
            "column, and the sentence that they form no compounds. Right, a metal vessel with a small round window of thick "
            "glass, and behind the window colourless crystals.")
def opening(c):
    page(c, FULL, 2.7)
    c.polygon([(0.4, 0.35), (6.1, 0.35), (6.1, 6.6), (0.4, 6.6)], fill="#EADFC5", width=0.7, color="muted")
    c.polygon([(0.3, 0.45), (6.0, 0.45), (6.0, 6.7), (0.3, 6.7)], fill="#FBF6E9", width=1.0)
    c.text((3.15, 6.2), "17. The inert gases", size="normalsize")
    c.segment((0.8, 5.85), (5.5, 5.85), width=0.6)
    for i, s in enumerate(GASES):
        y = 5.35 - 0.62 * i
        c.polygon([(0.8, y - 0.27), (1.55, y - 0.27), (1.55, y + 0.27), (0.8, y + 0.27)], fill="white", width=0.8)
        c.label((1.175, y), rf"\mathrm{{{s}}}", pos="center", size="footnotesize")
    say(c, 1.95, 4.55, ("These gases are inert.", "They form no compounds,", "because their outer shell", "is full."), step=0.45)
    for i, w in enumerate((3.4, 3.2, 3.5, 2.1)):
        c.segment((1.95, 3.1 - 0.3 * i), (1.95 + w, 3.1 - 0.3 * i), color="light", width=2.2)
    c.text((3.15, 1.35), "Question 1: Why do the inert", size="footnotesize")
    c.text((3.15, 0.95), "gases form no compounds?", size="footnotesize")
    x, y = 10.0, 3.75
    c.circle((x, y), 2.6, fill="#AEB6BF", color="ink", width=1.4)
    c.circle((x, y), 1.85, fill="#6B7480", color="ink", width=1.0)
    c.circle((x, y), 1.6, fill="#E8EFF3", color="ink", width=0.9)
    for a in range(0, 360, 45):
        u, v = x + 2.22 * math.cos(math.radians(a)), y + 2.22 * math.sin(math.radians(a))
        c.polygon(disc(u, v, 0.2, 0, 360, 7), fill="#D7DBE0", width=0.8)
    floor = [p for p in disc(x, y, 1.55, 200, 340, 40)]
    c.polygon([*floor], fill="#D5DEE4", color=None)
    for dx, dy, s, turn in ((-0.85, -0.75, 0.42, 12), (-0.2, -0.95, 0.5, -8), (0.55, -0.85, 0.46, 20), (0.95, -0.45, 0.3, 40),
                            (0.12, -0.3, 0.42, 30), (-0.5, -0.2, 0.32, -15)):
        t = math.radians(turn)
        pts = [(-s, -0.6 * s), (s, -0.6 * s), (s, 0.6 * s), (-s, 0.6 * s)]
        turned = [(x + dx + a * math.cos(t) - b * math.sin(t), y + dy + a * math.sin(t) + b * math.cos(t)) for a, b in pts]
        c.polygon(turned, fill="#FBFDFE", color="#64748B", width=0.8)
        c.segment(turned[3], (x + dx, y + dy), color="#94A3B8", width=0.5)
        c.segment(turned[1], (x + dx, y + dy), color="#94A3B8", width=0.5)
    c.path(disc(x, y, 1.38, 100, 150, 20), color="white", width=2.6)
    c.text((x, 0.7), "crystals of a xenon fluoride", size="footnotesize")
    c.text((x, 0.3), "behind thick glass", size="footnotesize")


@figure("i1-12-two-gaps-in-density", size=(FULL, 2.0), kind="graph",
        alt="A scale of the weight of one globe of gas from 2.296 to 2.314 grams. Nitrogen made from chemicals stands at 2.2990, "
            "nitrogen taken from the air at 2.3102. An arrow between them says 0.0112 grams. A dotted line at 2.3106 is the "
            "forecast for 1.18 percent of argon.")
def two_gaps(c):
    page(c, FULL, 2.0)
    x = lambda g: 1.0 + (g - 2.296) * 640                                                           # noqa: E731
    c.segment((0.6, 1.15), (12.9, 1.15), width=1.2)
    for k in range(0, 19, 2):
        g = 2.296 + 0.001 * k
        c.segment((x(g), 1.15), (x(g), 1.03), width=0.9)
        if k % 4 == 0:
            c.text((x(g), 1.0), f"{g:.3f}", pos="below", gap=2, size="footnotesize")
    c.text((6.7, 0.3), "weight of the gas in one globe (g)", size="footnotesize")
    a, b, f = x(2.2990), x(2.3102), x(2.2990 * (1 + 0.0118 * (39.948 / 28.0134 - 1)))
    assert abs(2.2990 * (1 + 0.0118 * (39.948 / 28.0134 - 1)) - 2.3106) < 2e-4
    for u, tone in ((a, "#0353C9"), (b, TONE["Ar"])):
        c.segment((u, 1.15), (u, 2.9), color=tone, width=1.0)
        c.circle((u, 1.75), 0.17, fill=tint(tone, 0.3), color=tone, width=1.2)
    c.arrow((a + 0.25, 2.55), (b - 0.05, 2.55), both=True, color=MARK, width=1.6)
    c.text(((a + b) / 2, 2.55), "0.0112 g, half a percent", pos="above", gap=4, size="footnotesize", color=MARK)
    say(c, a, 3.95, ("nitrogen made", "from chemicals", "2.2990 g"), pos="center")
    say(c, b - 0.5, 3.95, ("nitrogen taken", "from the air", "2.3102 g"), pos="center")
    c.segment((f, 1.15), (f, 3.4), color=WRONG, width=1.2, dash="dotted")
    say(c, f + 0.12, 2.0, ("our", "forecast"), color=WRONG)


@figure("i1-12-five-gases-in-four-years", size=(FULL, 2.3), kind="map",
        alt="A time line from 1865 to 1905. 1868: the line of helium in the light of the sun. 1894: argon, found by Rayleigh and "
            "Ramsay. 1895: helium as a gas, by Ramsay. 1898: krypton, neon and xenon, by Ramsay and Travers. 1900: radon, by "
            "Dorn. The distance from 1868 to 1894 is much longer than all the rest.")
def five_gases(c):
    page(c, FULL, 2.3)
    x = lambda t: 0.7 + (t - 1865) * 0.305                                                          # noqa: E731
    y = 2.6
    c.arrow((0.4, y), (13.1, y), width=1.6)
    for t in range(1870, 1906, 10):
        c.segment((x(t), y - 0.1), (x(t), y + 0.1), width=0.9)
        c.text((x(t), y - 0.12), str(t), pos="below", gap=2, size="footnotesize", color="muted")
    rows = ((1868, 4.3, 0.65, "He", ("1868: a yellow line", "in the light of the sun"), "center", 2.1),
            (1894, 1.0, 7.9, "Ar", ("1894: argon", "Rayleigh and Ramsay"), "center", 7.7),
            (1895, 4.3, 7.6, "He", ("1895: helium as a gas", "Ramsay"), "center", 8.15),
            (1898, 1.0, 10.9, "Kr", ("1898: krypton, neon, xenon", "Ramsay and Travers"), "center", 11.1),
            (1900, 4.3, 12.0, "Rn", ("1900: radon", "Dorn"), "center", 11.9))
    for t, h, _, s, words, pos, where in rows:
        side = 1 if h > y else -1
        c.path([(x(t), y), (x(t), y + 0.75 * side), (where, h - 0.45 * side)], width=1.0, color=TONE[s])
        c.circle((x(t), y), 0.13, fill=TONE[s], color="ink", width=0.7)
        say(c, where, h, words, pos=pos)
    c.arrow((x(1868) + 0.2, y + 0.55), (x(1895) - 0.12, y + 0.55), both=True, color=MARK, width=1.2)
    c.text((5.2, y + 0.55), "27 years without a substance", pos="above", gap=3, size="footnotesize", color=MARK)


@figure("i1-12-helium-in-the-sun", size=(FULL, 1.75), kind="spectrum",
        alt="A strip of the yellow part of the spectrum from 586 to 591 nanometres. Helium has one line at 587.6, sodium has "
            "two lines at 589.0 and 589.6. The distance from helium to the nearer sodium line is 1.4 nanometres.")
def in_the_sun(c):
    page(c, FULL, 1.75)
    x = lambda nm: 0.9 + (nm - 586) * 2.35                                                          # noqa: E731
    for i in range(50):
        a, b = x(586 + 0.1 * i), x(586.1 + 0.1 * i)
        c.polygon([(a, 1.25), (b, 1.25), (b, 2.75), (a, 2.75)], fill="#F6DE4B" if i % 2 else "#F7DD48", color=None)
    c.polygon([(x(586), 1.25), (x(591), 1.25), (x(591), 2.75), (x(586), 2.75)], width=1.0)
    for nm, tone, name in ((587.56, WRONG, "helium 587.6"), (589.00, "ink", "589.0"), (589.59, "ink", "589.6")):
        c.segment((x(nm), 1.25), (x(nm), 2.95), color=tone, width=2.4)
        c.text((x(nm), 2.95), name, pos="above", gap=3, size="footnotesize", color=tone)
    c.text(((x(589.0) + x(589.59)) / 2, 3.75), "sodium", size="footnotesize")
    c.arrow((x(587.56) + 0.05, 1.9), (x(589.0) - 0.05, 1.9), both=True, width=1.2)
    c.text((x(588.28), 1.9), "1.4 nm", pos="above", gap=3, size="footnotesize")
    for nm in range(586, 592):
        c.segment((x(nm), 1.25), (x(nm), 1.12), width=0.9)
        c.text((x(nm), 1.12), str(nm), pos="below", gap=2, size="footnotesize")
    c.text((6.8, 0.28), "wavelength in air (nm)", size="footnotesize")


def tile(c, x, y, s, fill="white", color="ink", mass="", dash="solid", w=0.84, h=0.8, ink="ink"):
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill=fill,
              color=color, width=1.0, dash=dash)
    if s:
        c.label((x, y + (0.13 if mass else 0)), rf"\mathrm{{{s}}}", pos="center", size="footnotesize", color=ink)
    if mass:
        c.text((x, y - 0.22), mass, size="footnotesize", color="muted")


HAL = (("", ""), ("F", "19"), ("Cl", "35"), ("Br", "80"), ("I", "127"))
ALK = (("Li", "7"), ("Na", "23"), ("K", "39"), ("Rb", "85"), ("Cs", "133"))
NOB = (("He", "4"), ("Ne", "20"), ("Ar", "40"), ("Kr", "84"), ("Xe", "131"))


@figure("i1-12-where-to-put-them", size=(FULL, 2.3), kind="periodic-table",
        alt="Two parts of the periodic table. Before 1894: the halogens F, Cl, Br, I, and beside them the alkali metals "
            "Li, Na, K, Rb, Cs with no gap. After 1900: a new column He, Ne, Ar, Kr, Xe stands between the two, and no old card "
            "has another neighbour above or below.")
def where_to_put(c):
    page(c, FULL, 2.3)
    c.text((2.6, 5.45), "before 1894", size="small")
    c.text((9.7, 5.45), "after 1900", size="small")
    for i in range(5):
        y = 4.55 - 0.9 * i
        s, m = HAL[i]
        if s:
            tile(c, 1.9, y, s, fill=tint("#16A34A", 0.75), mass=m)
            tile(c, 8.6, y, s, fill=tint("#16A34A", 0.75), mass=m)
        s, m = ALK[i]
        tile(c, 3.0, y, s, fill=tint("#7C3AED", 0.78), mass=m)
        tile(c, 10.8, y, s, fill=tint("#7C3AED", 0.78), mass=m)
        s, m = NOB[i]
        tile(c, 9.7, y, s, fill=tint(GOLD, 0.45), color=WRONG, mass=m)
    c.segment((2.45, 0.45), (2.45, 5.05), width=1.6, color=WRONG, dash="dashed")
    c.arrow((4.3, 2.75), (6.9, 2.75), width=2.0, color=WRONG)
    say(c, 5.6, 3.35, ("one new column", "slips in"), pos="center", color=WRONG)
    say(c, 1.15, 2.75, ("halo-", "gens"), pos="left", color="muted")
    say(c, 11.5, 2.75, ("alkali", "metals"), color="muted")


@figure("i1-12-check-new-column", size=(FULL, 2.05), kind="periodic-table",
        alt="Three small tables with the columns of Cl and Br, Na and K, Mg and Ca. In a, the new gas G stands under Na where K was, "
            "and K has moved one place on, under Mg. In b, G and K share one cell. In c, G stands in a new column between Cl and "
            "K.")
def check_new_column(c):
    page(c, FULL, 2.05)
    hal, alk, two = tint("#16A34A", 0.75), tint("#7C3AED", 0.78), tint("#2563EB", 0.78)
    new = tint(GOLD, 0.45)
    for k, name in enumerate("abc"):
        x0 = (0.8, 5.55, 9.4)[k]
        c.text((x0 + (1.4, 0.95, 1.4)[k], 4.75), f"({name})", size="small")
        for j, (up, low, tone) in enumerate((("F", "Cl", hal), ("Na", "K", alk), ("Mg", "Ca", two))):
            x = x0 + 0.95 * j + (0.95 if k == 2 and j else 0)
            tile(c, x, 3.55, up, fill=tone)
            if k != 0 or j == 0:
                tile(c, x, 2.65, "K, G" if k == 1 and j == 1 else low, fill=new if k == 1 and j == 1 else tone, color=WRONG if k == 1 and j == 1 else "ink")
        tile(c, x0, 1.75, "Br", fill=hal)
        x = x0 + 0.95
        if k == 0:
            tile(c, x, 2.65, "G", fill=new, color=WRONG)
            tile(c, x0 + 1.9, 2.65, "K", fill=alk, color=WRONG)
            tile(c, x0 + 2.85, 2.65, "Ca", fill=two)
            c.text((x0 + 1.4, 0.6), "G pushes K one place on", size="footnotesize")
        elif k == 1:
            c.text((x0 + 0.95, 0.6), "G and K share a place", size="footnotesize")
        else:
            tile(c, x, 3.55, "", color=WRONG, dash="dashed")
            tile(c, x, 2.65, "G", fill=new, color=WRONG)
            tile(c, x, 1.75, "", color=WRONG, dash="dashed")
            c.text((x0 + 1.4, 0.6), "G begins a new column", size="footnotesize")
