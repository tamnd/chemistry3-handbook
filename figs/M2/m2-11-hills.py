"""M2 Chapter 11, opening and Section 11.1: a note of Faraday, three views of silver iodide, a hill with a window, tries and hops, and two graphs."""

from _m2_11 import *
from chb.figlib import WIDE


def meter(c, x, y, share, r=0.62):
    """A round meter; share 0 is the left end of its scale and 1 the right end."""
    c.circle((x, y), r, fill="white", color=EDGE, width=1.4)
    for k in range(6):
        a = math.radians(150 - 24 * k)
        c.segment((x + 0.72 * r * math.cos(a), y + 0.72 * r * math.sin(a)), (x + 0.88 * r * math.cos(a), y + 0.88 * r * math.sin(a)), color=EDGE, width=0.9)
    a = math.radians(150 - 120 * share)
    c.segment((x, y - 0.25 * r), (x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a)), color=ROSE, width=1.8)


@figure("m2-11-opening-note-of-faraday", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Left, a sheet with words of Faraday from 1838: fluoride of lead stopped the current. Being heated, it acquired conducting powers before it was visibly red-hot in daylight. Right, the same solid between two wires, cold with the needle of a meter at zero, and hot with the needle turned to the right.")
def opening(c):
    page(c, FULL, 2.45)
    c.polygon([(0.4, 0.7), (6.2, 0.7), (6.2, 5.6), (0.4, 5.6)], fill="#FBF7EC", color="#B8A77A", width=1.1)
    words(c, 3.3, 5.1, "Michael Faraday, 1838", colour="mutedtext")
    lines(c, 3.3, 4.35, ("``Fluoride of lead [...]", "stopped the current.", "Being heated, it acquired", "conducting powers before", "it was visibly red-hot", "in daylight ...''"), line=0.55)
    for y, hot in ((4.0, False), (1.3, True)):
        ink = "#D97706" if hot else GREY
        c.path([(8.0, y), (7.3, y), (7.3, y + 1.15), (8.38, y + 1.15)], color=EDGE, width=1.3)
        c.path([(10.0, y), (10.7, y), (10.7, y + 1.15), (9.62, y + 1.15)], color=EDGE, width=1.3)
        meter(c, 9.0, y + 1.15, 0.85 if hot else 0.0, 0.62)
        c.polygon([(8.0, y - 0.4), (10.0, y - 0.4), (10.0, y + 0.28), (8.0, y + 0.28)], fill=tint(ink, 0.55), color=ink, width=1.3)
        words(c, 11.0, y + 0.55, "hot" if hot else "cold", "right")
        words(c, 11.0, y + 0.05, "still solid" if hot else "solid", "right", "mutedtext")


@figure("m2-11-three-views-silver-iodide", size=(FULL, 2.35), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a pale yellow grain. For the ions: large iodide ions in a square pattern with a few small silver ions between them and curved arrows from room to room. On paper: AgI, and the conductivity rises about 4000 times at 147 degrees Celsius.")
def views(c):
    page(c, FULL, 2.35)
    for x, t in ((1.9, "for the eye"), (6.7, "for the ions"), (11.5, "on paper")):
        words(c, x, 5.55, t, colour="mutedtext")
    for x in (3.7, 9.75):
        c.segment((x, 0.5), (x, 5.6), color=PALE, width=0.8)
    c.polygon([(0.9, 2.1), (1.2, 3.5), (2.1, 4.0), (2.9, 3.2), (2.7, 2.0), (1.8, 1.6)], fill="#F3E7A1", color="#A98F2B", width=1.4)
    c.polygon([(1.2, 3.5), (2.1, 4.0), (2.0, 2.9)], fill="#FAF3C8", color="#A98F2B", width=0.6)
    c.polygon([(2.1, 4.0), (2.9, 3.2), (2.0, 2.9)], fill="#E2D070", color="#A98F2B", width=0.6)
    s, x0, y0 = 1.18, 4.95, 0.85
    for i in range(4):
        for j in range(4):
            c.circle((x0 + s * i, y0 + s * j), 0.43, fill=tint(OTHERNEG, 0.8), color=OTHERNEG, width=0.9)
            words(c, x0 + s * i, y0 + s * j, "$-$")
    for a, b, p, q in ((0.5, 0.5, 0.5, 1.5), (1.5, 1.5, 2.5, 1.5), (2.5, 2.5, 1.5, 2.5), (1.5, 0.5, 2.5, 0.5)):
        arrow(c, (x0 + s * a, y0 + s * b), (x0 + s * p, y0 + s * q), RED, 0.25, 1.3)
        ion(c, x0 + s * a, y0 + s * b, "Ag+", 0.58)
    c.text((11.5, 4.3), r"$\mathrm{AgI}$", size="Huge")
    lines(c, 11.5, 3.1, ("at 147 °C the", "conductivity", "rises about", "4000 times"), line=0.48)


@figure("m2-11-hill-and-window", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Left, above: a sodium ion in a row, two chloride ions that nearly close the way, and behind them an empty place. Below it a curve of the energy with two low places and a hill of 0.80 electronvolts between them, right under the narrow way. Right: three chloride ions that touch leave a window. A sodium ion needs 282 picometres from its middle to a chloride ion, and the window gives 230.")
def window(c):
    page(c, FULL, 2.9)
    s, x0, y0 = 2.9, 2.0, 5.5
    for dy in (-0.98, 0.98):
        c.circle((x0 + s / 2, y0 + dy), 0.78, fill=tint(NEG, 0.8), color=NEG, width=0.9)
        words(c, x0 + s / 2, y0 + dy, "$-$")
    for i in (0,):
        ion(c, x0, y0, "Na+", 1.35)
    empty(c, x0 + s, y0, "Na+", 1.35, 1.6)
    c.arrow((x0 + 0.6, y0), (x0 + s - 0.6, y0), color=RED, width=1.8)
    on = hill(c, x0, 1.25, s, 2.0, ends=0.24, ink=TEAL, width=2.4)
    c.circle((on(0)[0], on(0)[1] + 0.17), 0.17, fill=tint(POS, 0.5), color=POS, width=1.0)
    for u, a, b in ((0, y0 - 0.55, 1.75), (1, y0 - 0.55, 1.4)):
        c.segment((x0 + s * u, a), (x0 + s * u, b), color="#9CA3AF", width=0.8, dash="dashed")
    top = on(0.5)
    c.segment((on(0)[0], 1.25), (6.1, 1.25), color=GREY, width=0.8, dash="dashed")
    c.segment((top[0], top[1]), (6.1, top[1]), color=GREY, width=0.8, dash="dashed")
    c.arrow((5.95, 1.25), (5.95, top[1]), color="ink", width=1.2)
    words(c, 6.07, 2.25, "0.80 eV", "right")
    words(c, x0, 0.6, "place")
    words(c, x0 + s / 2, 0.6, "window")
    words(c, x0 + s, 0.6, "place")
    c.segment((7.75, 0.5), (7.75, 6.9), color=PALE, width=0.8)
    m, r = (10.7, 3.75), 1.23
    pts = [(m[0] + 2 * r / math.sqrt(3) * math.cos(math.radians(a)), m[1] + 2 * r / math.sqrt(3) * math.sin(math.radians(a))) for a in (90, 210, 330)]
    for p in pts:
        c.circle(p, r, fill=tint(NEG, 0.85), color=NEG, width=0.9)
        c.circle(p, 0.05, fill=NEG, color=NEG)
    c.segment(m, pts[1], color="ink", width=1.2)
    c.circle(m, 0.06, fill=RED, color=RED)
    c.circle(m, r * 102 / 199.4, fill="none", color=RED, width=1.4, dash="dashed")
    words(c, 10.7, 6.75, "the window from the front")
    words(c, 10.7, 1.15, "room from middle to middle: 230 pm")
    words(c, 10.7, 0.62, "wanted: 282 pm", colour=RED)


@figure("m2-11-tries-and-hops", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Left, a hill of 0.80 electronvolts between two places. Beside it, drawn to the same scale, three short bars show the energy k T at 300, 600 and 1000 kelvin: they are 31, 15 and 9 times lower than the hill. Right, a table: at 300 kelvin one try in 28 million million is a hop, one hop in 2.7 seconds. At 600 kelvin one try in 5.2 million, 1.9 million hops in a second. At 1000 kelvin one try in 11,000, 930 million hops in a second.")
def tries(c):
    page(c, FULL, 2.6)
    on = hill(c, 1.0, 1.3, 2.3, 4.0, ends=0.3, ink=TEAL, width=2.4)
    c.circle((1.0, 1.3 + 0.19), 0.19, fill=tint(POS, 0.5), color=POS, width=1.0)
    words(c, on(0.5)[0], 5.65, "0.80 eV", colour=TEAL)
    for k, (t, ink) in enumerate(((300, BLUE), (600, AMBER), (1000, ROSE))):
        x = 4.15 + 0.62 * k
        c.polygon([(x - 0.2, 1.3), (x + 0.2, 1.3), (x + 0.2, 1.3 + 4.0 * KB * t / 0.8), (x - 0.2, 1.3 + 4.0 * KB * t / 0.8)], fill=tint(ink, 0.3), color=ink, width=1.0)
        words(c, x, 1.0, str(t), size="footnotesize")
    c.segment((3.8, 1.3), (5.75, 1.3), color=EDGE, width=0.9)
    words(c, 4.77, 2.3, "$k_\\mathrm{B}T$")
    words(c, 4.77, 0.52, "temperature in K", size="footnotesize", colour="mutedtext")
    table(c, 6.25, 5.3, (1.35, 3.0, 2.75), (("at", "one hop in", "hops in a second"), ("300 K", "28 million million tries", "0.36"), ("600 K", "5.2 million tries", "1.9 million"), ("1000 K", "11,000 tries", "930 million")), line=0.85)
    note(c, 13.35, 0.5, "model with $10^{13}$ tries in a second")


TS = (1000, 700, 500, 400, 350, 300)


@figure("m2-11-hops-against-temperature", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Hops in one second on log paper against the temperature, spaced as one over T from 1000 to 300 kelvin. Four straight lines come from one point at the far left. With a hill of 0.1 electronvolts the line is nearly level and ends near 10 to the 11. With 0.4 it ends near 2 million, with 0.8 near 0.4 and with 1.2 near 10 to the minus 7.")
def lines_of_hills(c):
    page(c, FULL, 3.0)
    at = plot(c, 1.6, 1.25, 8.7, 5.4, (0.95, 3.42), (-9, 14), [1000 / t for t in TS], [-8, -4, 0, 4, 8, 12], "temperature in K", "hops in one second", xwords=[str(t) for t in TS], ywords=[tens(k) for k in (-8, -4, 0, 4, 8, 12)])
    for e, ink in ((0.1, ROSE), (0.4, AMBER), (0.8, TEAL), (1.2, BLUE)):
        f = lambda u, e=e: math.log10(rate(e, 1000 / u))
        curve(c, at, f, 1.0, 1000 / 300, ink, 2.2, n=2)
        words(c, 10.45, at(3, f(1000 / 300))[1], f"{e:.1f} eV", "right", ink)
    words(c, 10.45, at(3, 13.4)[1], "height of the hill:", "right", INK2)
    note(c, 13.35, 0.3, "model")


@figure("m2-11-check-which-hill", size=(WIDE, 2.35), aspect="auto", kind="graph",
        alt="Hops in one second as powers of ten against 1000 over T from 1.0 to 2.0. Line A falls from 10 to the 9 to 10 to the 5. Line B falls from 10 to the 11 to 10 to the 10.")
def which(c):
    page(c, WIDE, 2.35)
    at = plot(c, 1.7, 1.2, 7.4, 3.9, (1, 2), (4, 12), (1, 1.2, 1.4, 1.6, 1.8, 2), (4, 6, 8, 10, 12), "1000 K / $T$", "hops in one second", ywords=[tens(k) for k in (4, 6, 8, 10, 12)])
    for a, b, ink, t in ((9, 5, TEAL, "A"), (11, 10, ROSE, "B")):
        c.segment(at(1, a), at(2, b), color=ink, width=2.4)
        words(c, at(2, b)[0] + 0.2, at(2, b)[1], t, "right", ink)
    note(c, 10.7, 5.6, "invented")
