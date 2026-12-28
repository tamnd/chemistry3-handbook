"""I3, Chapter 9, the opening and Section 1: labels, the scale and the fire. fig:slk-opening, fig:slk-scale, fig:slk-which-burns, fig:slk-minus,
fig:slk-check-order."""

import math

from _i3 import CARBON, EDGE, GIFT, METAL, OTHER, SHORE, SOFT, bold, ce, page, say
from _i3_09 import EN, ball, cube, magnesium, pair, words
from _i3_complex import Mol, draw
from chb.figlib import FULL, figure, tint

FIRE, WATER, SKIN = "#C2410C", "#1D4ED8", "#7E22CE"


@figure("i3-09-opening-three-labels", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Three labels. Under CH3Li a cube of four lithium and four carbon atoms. Under Zn(CH3)2 a straight molecule. Under RMgX four different particles: "
            "RMgX, R2Mg, MgX2 and a pair with two halogens as bridges, and a question mark.")
def opening(c):
    page(c, FULL, 2.95)
    for k, (formula, found) in enumerate((("CH3Li", "cubes of four"), ("Zn(CH3)2", "short lines"), ("RMgX", "a mixture"))):
        x = 2.25 + 4.5 * k
        c.rounded_rect(x - 1.6, 6.05, x + 1.6, 7.15, 0.14, color=EDGE, width=1.6, fill="white")
        c.rounded_rect(x - 1.5, 6.15, x + 1.5, 7.05, 0.08, color=SHORE, width=0.6)
        say(c, x, 6.6, ce(formula), size="Large")
        c.arrow((x, 5.9), (x, 5.35), color=SHORE, width=1.4)
        say(c, x, 0.45, found)
    draw(c, (2.25, 2.95), cube(), 48, 24, 0.55, letters=("Li",), size=0.9)
    line = Mol().atom("Zn", (0, 0, 0))
    for s in (-1, 1):
        line.atom("C", (0, 1.93 * s, 0), 0)
        n = len(line.atoms) - 1
        for a in (90, 210, 330):
            b = math.radians(a + (0 if s > 0 else 60))
            line.atom("H", (1.02 * math.cos(b), s * 2.3, 1.02 * math.sin(b)), n)
    draw(c, (6.75, 2.95), line, 12, 10, 0.62, letters=("Zn",))
    magnesium(c, 10.15, 4.35, "RX", 12)
    magnesium(c, 12.35, 3.75, "RR", -20)
    magnesium(c, 10.1, 2.95, "XX", -8)
    pair(c, 11.5, 1.7, 8)
    say(c, 12.95, 2.75, bold("?"), size="LARGE", color="#B45309")


ORDER = (("Li", "lithium"), ("Mg", "magnesium"), ("Al", "aluminium"), ("Zn", "zinc"), ("Sn", "tin"), ("Hg", "mercury"), ("Pb", "lead"))


@figure("i3-09-scale-of-polarity", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Seven bars for the electronegativity of carbon minus that of the metal: lithium 1.57, magnesium 1.24, aluminium 0.94, zinc 0.90, tin 0.59, mercury "
            "0.55, lead 0.22. A dashed line at 0.89 is the bond between carbon and oxygen.")
def scale(c):
    page(c, FULL, 2.6)
    k, x0 = 5.4, 3.3
    for i, (s, name) in enumerate(ORDER):
        y, d = 5.9 - 0.68 * i, EN["C"] - EN[s]
        say(c, 0.2, y, name, pos="right")
        say(c, 3.1, y, ce(f"{s}-C"), pos="left")
        c.rounded_rect(x0, y - 0.24, x0 + k * d, y + 0.24, 0.04, color=METAL, width=1.0, fill=tint(GIFT, 0.82 - 0.45 * d / 1.57))
        say(c, x0 + k * d + 0.15, y, f"{d:.2f}", pos="right")
    o = x0 + k * 0.89
    c.segment((o, 1.0), (o, 6.3), color=OTHER, width=1.2, dash="dashed")
    say(c, o, 0.78, "carbon and oxygen: 0.89", color=OTHER)
    say(c, x0, 0.25, "electronegativity of carbon minus that of the metal", pos="right", color="mutedtext")


ROWS = (("n-butyllithium", 1, 1, "burns skin, eyes"), ("trimethylaluminium", 1, 1, "burns skin, eyes"), ("diethylzinc", 1, 1, "burns skin, eyes"),
        ("methylmagnesium bromide", 0, 1, "burns skin, eyes"), ("tetramethyltin", 0, 0, "fatal on the skin"), ("dimethylmercury", 0, 0, "fatal on the skin"),
        ("tetramethyllead", 0, 0, "fatal on the skin"), ("tetraethyllead", 0, 0, "fatal on the skin"))


@figure("i3-09-which-one-burns", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table of eight substances. Butyllithium, trimethylaluminium and diethylzinc catch fire by themselves in air. These three and methylmagnesium bromide "
            "give off burning gases with water and burn skin and eyes. The compounds of tin, mercury and lead have no line for air and water, and are fatal on "
            "the skin.")
def burns(c):
    page(c, FULL, 2.55)
    edges = (0.15, 4.95, 7.6, 10.2, 13.35)
    h = 0.66
    top = 5.6
    c.rounded_rect(edges[0], top, edges[-1], top + 0.7, 0.05, color=None, fill=tint(SHORE, 0.72))
    say(c, 0.3, top + 0.35, bold("substance"), pos="right")
    for k, t in enumerate(("in air", "with water", "on the body")):
        say(c, (edges[k + 1] + edges[k + 2]) / 2, top + 0.35, bold(t))
    for i, (name, air, water, body) in enumerate(ROWS):
        y = top - (i + 0.5) * h
        say(c, 0.3, y, name.replace("n-", r"\textit{n}-"), pos="right")
        for k, (there, text, hue) in enumerate(((air, "burns by itself", FIRE), (water, "gases that burn", WATER), (1, body, SKIN))):
            if there:
                c.rounded_rect(edges[k + 1] + 0.06, y - h / 2 + 0.05, edges[k + 2] - 0.06, y + h / 2 - 0.05, 0.06, color=hue, width=0.7,
                               fill=tint(hue, 0.7 if body[0] == "f" and k == 2 else 0.88))
                say(c, (edges[k + 1] + edges[k + 2]) / 2, y, text, size="small")
        c.segment((edges[0], y - h / 2), (edges[-1], y - h / 2), color=SHORE, width=0.6)


def egg(a, ra, b, rb, n=40):
    """The outline round two circles on one height, a with radius ra on the left."""
    t = math.acos((ra - rb) / (b[0] - a[0]))
    left = [(a[0] + ra * math.cos(t + (2 * math.pi - 2 * t) * k / n), a[1] + ra * math.sin(t + (2 * math.pi - 2 * t) * k / n)) for k in range(n + 1)]
    right = [(b[0] + rb * math.cos(-t + 2 * t * k / n), b[1] + rb * math.sin(-t + 2 * t * k / n)) for k in range(n + 1)]
    return left + right


@figure("i3-09-minus-on-carbon", size=(FULL, 1.75), aspect="auto", kind="orbital",
        alt="Three clouds, each between carbon on the left and a metal on the right. With lithium the cloud is a wide ball round carbon with a thin end at lithium. "
            "With zinc it leans to carbon. With mercury it is nearly even.")
def minus(c):
    page(c, FULL, 1.75)
    for k, (s, ra, rb, note) in enumerate((("Li", 1.0, 0.2, "almost all at carbon"), ("Zn", 0.86, 0.5, "leans to carbon"), ("Hg", 0.78, 0.68, "close to even"))):
        x = 1.35 + 4.5 * k
        a, b = (x, 2.65), (x + 1.75, 2.65)
        c.polygon(egg(a, ra, b, rb), fill=tint(GIFT, 0.72), color=GIFT, width=1.1)
        c.segment(a, b, color="#7B8797", width=2.0)
        ball(c, *a, "C", 0.25)
        ball(c, *b, s, 0.3)
        say(c, x + 0.87, 1.2, note)
        say(c, x + 0.87, 0.55, f"difference {EN['C'] - EN[s]:.2f}", color="mutedtext")


@figure("i3-09-check-order-by-polarity", size=(FULL, 1.1), aspect="auto", kind="graph",
        alt="Five bonds with the electronegativities of their atoms: carbon 2.55 with aluminium 1.61, with chlorine 3.16, with mercury 2.00, with magnesium 1.31 and "
            "with tin 1.96.")
def check_order(c):
    page(c, FULL, 1.1)
    for k, s in enumerate(("Al", "Cl", "Hg", "Mg", "Sn")):
        x = 0.8 + 2.7 * k
        c.segment((x, 1.75), (x + 1.2, 1.75), color="#7B8797", width=2.4)
        for y, t in ((x, "C"), (x + 1.2, s)):
            c.circle((y, 1.75), 0.32, fill=tint(CARBON, 0.7) if t == "C" else SOFT, color=CARBON if t == "C" else EDGE, width=1.1)
            c.label((y, 1.75), rf"\mathrm{{{t}}}", pos="center", gap=0, tick=True)
            say(c, y, 0.95, f"{EN[t]:.2f}")
