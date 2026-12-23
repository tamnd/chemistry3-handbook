"""I1, Chapter 13, Section 3: the speed of the first electron, what it does to an atom, and what one sees of it."""

import math

from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el

from _i1_13 import DOWN, MARK, MERCURY, UP, box, cross, frame, gamma, light, page, rect, say, speed, words

COLOURS = "real"   # dark mode of the site keeps them

GOLD = "#E6B422"                                            # the colour of the metal
LIGHT = 299792.458                                           # km/s
VOLTS = {"measured": 2.11, "with": 2.13, "without": 0.39}     # V, Ahuja and others 2011
EARLY = 105                                                  # K, Calvo and others 2013
assert round(LIGHT * speed(80), -3) == 175000


@figure("i1-13-speed-of-the-first-electron", size=(0.95 * FULL, 2.8), kind="graph",
        alt="Two lines over the number of protons from 0 to 100, in percent. The upper one, the speed as a share of the speed of light, is straight: carbon 4, zinc 22, "
            "gold, mercury and lead between 58 and 60. The lower one, by how much the orbit is smaller, starts flat and bends up: zinc 2, mercury 19.")
def speeds(c):
    page(c, 0.95 * FULL, 2.8)
    f = frame(c, (0, 100), (0, 80), (1.1, 0.95, 9.3, 6.2), xticks=(0, 20, 40, 60, 80, 100), yticks=(0, 20, 40, 60, 80), name=r"\text{percent}")
    c.label((9.3, 0.18), r"\text{protons } Z", pos="left", gap=0, size="footnotesize")
    c.segment(f(0, 0), f(100, 100 * speed(100)), color=MARK, width=2.2)
    f.curve(lambda z: 100 * (1 - 1 / gamma(z)), 0, 100, color=DOWN, width=2.2)
    for s, z, v, side in (("C", 6, 4, "above"), ("Zn", 30, 22, "above left"), ("Au", 79, None, ""), ("Hg", 80, 58, ""), ("Pb", 82, None, "")):
        for y in (100 * speed(z), 100 * (1 - 1 / gamma(z))):
            c.circle(f(z, y), 0.095, fill=el.colour(s), width=0.8)
        if side:
            c.label(f(z, 100 * speed(z)), rf"\mathrm{{{s}}},\ {say(100 * speed(z), v)}\,\%", pos=side, gap=5, size="footnotesize")
    c.label(f(30, 2.4), say(100 * (1 - 1 / gamma(30)), 2.4, 1) + r"\,\%", pos="above", gap=5, size="footnotesize")
    c.label(f(80, 18.8), say(100 * (1 - 1 / gamma(80)), 19) + r"\,\%", pos="above left", gap=5, size="footnotesize")
    for s, z, y0, name in (("Pb", 82, 5.7, "lead, 82"), ("Hg", 80, 5.0, "mercury, 80"), ("Au", 79, 4.3, "gold, 79")):
        c.segment(f(z, 100 * speed(z)), (9.75, y0), color="muted", width=0.6)
        words(c, 9.85, y0, name, "right")
        assert s in el.element(s).symbol
    words(c, 9.75, 3.0, "speed, as a share", "right", MARK)
    words(c, 9.75, 2.58, "of that of light", "right", MARK)
    words(c, 9.75, 1.85, "how much smaller", "right", DOWN)
    words(c, 9.75, 1.43, "the first orbit is", "right", DOWN)


@figure("i1-13-orbit-shrinks", size=(FULL, 2.75), kind="orbital",
        alt="Two pictures of a mercury atom. Left, the innermost circle, enlarged: dashed without relativity, solid with it and 19 percent smaller. Right, the outer shells: "
            "the 6s circle has moved in from its dashed line, and the 5d circle has moved out from its dashed line. Arrows show the directions.")
def shrinks(c):
    page(c, FULL, 2.75)
    box(c, 0.04, 0.05, 6.6, 6.9)
    box(c, 6.84, 0.05, 13.42, 6.9)
    x, y, r0 = 3.32, 3.75, 2.05
    r = r0 / gamma(80)
    c.circle((x, y), r0, fill=None, color="muted", width=1.2, dash="dashed")
    c.circle((x, y), r, fill=tint(UP, 0.86), color=UP, width=2.4)
    c.circle((x, y), 0.11, fill="ink", width=0.5)
    words(c, x, y + 0.4, "80+")
    for a in (0, 90, 180, 270):
        u, v = math.cos(math.radians(a + 45)), math.sin(math.radians(a + 45))
        c.arrow((x + (r0 + 0.42) * u, y + (r0 + 0.42) * v), (x + (r + 0.04) * u, y + (r + 0.04) * v), color=UP, width=1.8)
    words(c, x, 6.5, "1s, enlarged")
    c.label((x, 1.05), rf"r/r_0 = {say(1 / gamma(80), 0.812, 3)}", pos="center", gap=0)
    words(c, x, 0.5, "19 percent smaller")
    x = 10.13
    for old, new, colour in ((2.45, 2.05, UP), (1.05, 1.32, DOWN)):
        c.circle((x, y), old, fill=None, color="muted", width=1.2, dash="dashed")
        c.circle((x, y), new, fill=None, color=colour, width=2.4)
        for a in (35, 145, 215, 325):
            u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
            c.arrow((x + old * u, y + old * v), (x + new * u, y + new * v), color=colour, width=1.8)
    c.circle((x, y), 0.11, fill="ink", width=0.5)
    c.label((x, y + 2.05), r"6\mathrm{s}", pos="below", gap=4, color=UP)
    c.label((x, y + 1.05), r"5\mathrm{d}", pos="below", gap=4, color=DOWN)
    words(c, x, 6.5, "the outer orbitals")
    words(c, x, 0.95, "s draws in, d moves out")
    words(c, x, 0.5, "direction only, not to scale", color="muted")


@figure("i1-13-mercury-melts-early", size=(0.85 * FULL, 1.75), kind="graph",
        alt="Two bars on a scale of temperature. Computed without relativity, mercury would melt at 339 kelvin. As it is, it melts at 234 kelvin. The gap is 105 kelvin. A dashed "
            "line marks a room at 298 kelvin; it lies between the ends of the two bars.")
def melts_early(c):
    page(c, 0.85 * FULL, 1.75)
    f = frame(c, (0, 350), (0, 3), (2.0, 0.95, 10.9, 3.7), xticks=(0, 100, 200, 300))
    c.label((10.9, 0.18), r"\text{melting point, K}", pos="left", gap=0, size="footnotesize")
    for y, t, colour, name in ((2.0, 234.32 + EARLY, tint(DOWN, 0.55), "without"), (0.75, 234.32, MERCURY, "as it is")):
        rect(c, *f(0, y - 0.4), *f(t, y + 0.4), fill=colour)
        words(c, 1.85, f(0, y)[1], name, "left")
    c.label(f(339.3, 2.0), say(234.32 + EARLY, 339), pos="right", gap=4, size="footnotesize")
    c.label(f(234.3, 0.75), say(234.32, 234), pos="right", gap=4, size="footnotesize")
    c.segment(f(298.15, 0), f(298.15, 3), color="muted", width=1.0, dash="dashed")
    words(c, f(298.15, 0)[0], 4.05, "a room")


@figure("i1-13-gold-yellow-silver-white", size=(FULL, 2.5), kind="spectrum",
        alt="Two bands of light from 1.5 to 4 electronvolts, with the colours from red over green to violet, and then ultraviolet. In the upper band, with relativity, a grey cover "
            "starts at 1.9 electronvolts and lies over all but the red; beside it a yellow ring. In the lower band the cover starts at 3.5, beyond violet; "
            "beside it a white ring.")
def gold(c):
    page(c, FULL, 2.5)
    f = frame(c, (1.5, 4.0), (0, 1), (0.6, 0.95, 9.4, 5.6), xticks=(1.5, 2, 2.5, 3, 3.5, 4))
    c.label((9.4, 0.18), r"\text{energy of the light, eV}", pos="left", gap=0, size="footnotesize")
    n = 100
    for y0, start, metal, ring in ((3.55, 1.9, "with relativity", GOLD), (1.15, 3.5, "without", "#D7DBE0")):
        for i in range(n):
            a, b = 1.5 + 2.5 * i / n, 1.5 + 2.5 * (i + 1) / n
            nm = 1239.84 / ((a + b) / 2)
            colour = light(nm) if nm > 380 else tint("#7C3AED", 0.72)
            rect(c, f(a, 0)[0], y0, f(b, 0)[0] + 0.01, y0 + 1.55, fill=colour, color=None)
        rect(c, f(1.5, 0)[0], y0, f(4, 0)[0], y0 + 1.55, width=0.9)
        x = f(start, 0)[0]
        rect(c, x, y0 + 0.35, f(4, 0)[0], y0 + 1.2, fill="#4B5563", color="ink", width=0.9)
        words(c, (x + f(4, 0)[0]) / 2, y0 + 0.77, "taken" if start > 3 else "taken by the metal", color="white")
        c.segment((x, y0 - 0.12), (x, y0 + 1.67), width=2.0)
        c.label((x, y0 + 1.62), rf"{start}", pos="above", gap=2, size="footnotesize")
        c.circle((11.6, y0 + 0.78), 0.72, fill=ring, width=1.0)
        c.circle((11.6, y0 + 0.78), 0.5, fill="white", width=1.0)
        words(c, 11.6, y0 - 0.25, metal)
    words(c, f(3.75, 0)[0], 5.42, "ultraviolet", color="muted")


@figure("i1-13-battery-with-and-without", size=(0.9 * FULL, 2.3), kind="graph",
        alt="Three bars in volts for one cell of a car battery: measured 2.11, computed with relativity 2.13, computed without it 0.39. A dashed outline over the last bar "
            "shows the missing 1.74 volts.")
def battery(c):
    page(c, 0.9 * FULL, 2.3)
    f = frame(c, (0, 3), (0, 2.5), (1.0, 0.75, 11.6, 5.0), yticks=(0, 0.5, 1, 1.5, 2), name=r"\text{volts of one cell}")
    for n, (key, colour, name) in enumerate((("measured", "#9AA1AB", "measured"), ("with", MARK, "with relativity"), ("without", tint(MARK, 0.5), "without relativity"))):
        v = VOLTS[key]
        if key == "without":
            rect(c, *f(n + 0.22, v), *f(n + 0.78, VOLTS["with"]), fill=None, color="ink", width=0.01)
            for a, b in ((f(n + 0.22, v), f(n + 0.22, 2.13)), (f(n + 0.22, 2.13), f(n + 0.78, 2.13)), (f(n + 0.78, 2.13), f(n + 0.78, v))):
                c.segment(a, b, color=MARK, width=1.2, dash="dashed")
            c.label(f(n + 0.5, 1.35), say(VOLTS["with"] - v, 1.74, 2) + r"\ \text{V}", pos="center", gap=0, size="footnotesize", color=MARK)
            words(c, f(n + 0.5, 0)[0], f(0, 1.1)[1], "relativity", color=MARK)
        rect(c, *f(n + 0.22, 0), *f(n + 0.78, v), fill=colour)
        c.label(f(n + 0.5, v), f"{v:.2f}", pos="above", gap=3, size="footnotesize")
        words(c, f(n + 0.5, 0)[0], 0.35, name)


@figure("i1-13-misconception-relativity", size=(FULL, 2.3), kind="drawing",
        alt="Two fields. Left, crossed out: a rocket over the curve of the Earth, with the words only for rockets. Right, three bars as shares of the speed of light: a rocket "
            "with 11 kilometres in one second is a hairline, the first electron of mercury with 175,000 reaches 58 percent, light is the full bar.")
def rockets(c):
    page(c, FULL, 2.3)
    box(c, 0.04, 0.05, 4.9, 5.8)
    ground = [(0.1 + 0.0474 * i, 0.72 + 0.75 * math.sin(math.pi * i / 100)) for i in range(101)]
    c.polygon(ground, fill=tint(UP, 0.6), color="muted", width=0.8)
    x, y = 2.47, 3.35
    c.polygon([(x - 0.36, y - 0.9), (x - 0.75, y - 1.25), (x - 0.75, y - 0.6), (x - 0.36, y - 0.2)], fill=tint("muted", 0.3), width=0.8)
    c.polygon([(x + 0.36, y - 0.9), (x + 0.75, y - 1.25), (x + 0.75, y - 0.6), (x + 0.36, y - 0.2)], fill=tint("muted", 0.3), width=0.8)
    c.polygon([(x - 0.36, y - 1.0), (x + 0.36, y - 1.0), (x + 0.36, y + 0.9), (x + 0.2, y + 1.4), (x, y + 1.75), (x - 0.2, y + 1.4), (x - 0.36, y + 0.9)], fill="white", width=1.0)
    c.circle((x, y + 0.6), 0.17, fill=tint(UP, 0.5), width=0.8)
    c.polygon([(x - 0.22, y - 1.02), (x + 0.22, y - 1.02), (x, y - 1.75)], fill=GOLD, color=DOWN, width=0.8)
    words(c, x, 0.4, "“only for rockets”")
    cross(c, 0.6, 0.95, 4.35, 5.5)
    box(c, 5.15, 0.05, 13.42, 5.8, color=MARK, width=1.4)
    x0, long = 5.6, 5.4
    for y, v, name, colour, tail in ((4.55, 11, "a rocket that leaves the Earth", "ink", "11 km/s"), (3.0, LIGHT * speed(80), "the first electron of mercury", MARK, "175,000 km/s"),
                                     (1.45, LIGHT, "light", "#E3B505", "299,792 km/s")):
        w = max(long * v / LIGHT, 0.01)
        words(c, x0, y + 0.52, name, "right")
        if v < 100:
            c.segment((x0, y - 0.25), (x0, y + 0.25), color=colour, width=0.8)
        else:
            rect(c, x0, y - 0.25, x0 + w, y + 0.25, fill=colour, width=0.8)
        words(c, x0 + w + 0.12, y, tail, "right")


@figure("i1-13-check-trust-the-estimate", size=(0.95 * FULL, 2.3), kind="graph",
        alt="Five rows, each with a bar for the shrink that the formula gives. 1s of an ion with one electron, mercury 79 plus: 19 percent. 1s of a mercury atom: 19. 6s of a mercury atom: 19. "
            "5d of a gold atom: 18. 1s of a carbon atom: 0.1 percent, a bar that is hardly seen.")
def trust(c):
    page(c, 0.95 * FULL, 2.3)
    rows = ((r"1\mathrm{s}\text{ of the ion }\mathrm{Hg}^{79+}", 80, 19), (r"1\mathrm{s}\text{ of a mercury atom}", 80, 19), (r"6\mathrm{s}\text{ of a mercury atom}", 80, 19),
            (r"5\mathrm{d}\text{ of a gold atom}", 79, 18), (r"1\mathrm{s}\text{ of a carbon atom}", 6, 0.1))
    words(c, 5.2, 5.45, "smaller by, from the formula", "right", "muted")
    for n, (name, z, v) in enumerate(rows):
        y, e = 4.75 - 0.98 * n, 100 * (1 - 1 / gamma(z))
        c.label((0.1, y), rf"{n + 1}.\ \ " + name, pos="right", gap=0, size="footnotesize")
        rect(c, 5.2, y - 0.3, 5.2 + 0.3 * e, y + 0.3, fill=tint(MARK, 0.3), width=0.8)
        c.label((5.2 + 0.3 * e, y), say(e, v, 1 if v < 1 else 0) + r"\,\%", pos="right", gap=5, size="footnotesize")
    c.segment((5.2, 0.35), (5.2, 5.15), width=1.0)


