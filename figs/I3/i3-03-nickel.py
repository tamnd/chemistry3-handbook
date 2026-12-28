"""I3, Chapter 3, the opening and Section 1. fig:cbo-opening, fig:cbo-danger, fig:cbo-valve, fig:cbo-travel, fig:cbo-three-views, fig:cbo-equilibrium,
fig:cbo-check-mond."""

import math

from _i3 import DISC, EDGE, GIFT, METAL, OTHER, SHORE, SOFT, bold, ce, curl, page, panel, say
from _i3_03 import BAND, FIVE, Ruler, co
from _i3_complex import FOUR, SIX, draw, star
from chb.figlib import FULL, figure, tint

HOT, AIR, SOOT = "#B45309", "#0E7490", "#1F2937"


@figure("i3-03-opening-five-bands", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A ruler of wavenumbers from 2250 to 1700. A grey mark at 2143 is free carbon monoxide. Five marks are octahedra with six carbon monoxide: the iron ion "
            "with charge 2+ at 2204, the manganese ion with 1+ at 2098, chromium without a charge at 2000, the vanadium ion with 1- at 1860 and the titanium ion with 2- at 1747.")
def opening(c):
    page(c, FULL, 2.35)
    r = Ruler(c, 0.6, 12.9, 2250, 1700, 1.35)
    r.axis((2200, 2100, 2000, 1900, 1800, 1700), "light that is taken: wavenumber in cm⁻¹")
    x = r.at(2143)
    c.segment((x, 1.35), (x, 2.75), color=SHORE, width=3.0)
    say(c, x, 3.02, "$2143$", color="mutedtext")
    co(c, (x, 4.62), 90, far=0.66, r=0.2)
    say(c, x, 4.1, "by itself", size="small", color="mutedtext")
    for name, key, _ in FIVE:
        x = r.at(BAND[key])
        c.segment((x, 1.35), (x, 2.75), color=GIFT, width=3.0)
        say(c, x, 3.02, bold(f"{BAND[key]:.0f}"), color=GIFT)
        say(c, x, 3.55, ce(name), size="small")
        draw(c, (x, 4.75), star("M", SIX, 1.95), turn=25, tilt=18, scale=0.26, size=1.1, stick=1.6)


@figure("i3-03-danger-of-a-metal-gas", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table of danger lines. Carbon monoxide: a gas without colour and smell, it burns easily, poisonous if breathed in. Nickel carbonyl: a liquid, its vapour burns "
            "easily, fatal if breathed in, may harm an unborn child, suspected of causing cancer. Last line: only people in a plant built for it work with them.")
def danger(c):
    page(c, FULL, 2.2)
    xs = (0.1, 3.0, 8.2, 13.36)
    top, h = 5.42, 0.62
    c.rounded_rect(xs[0], top - h, xs[-1], top, 0.06, color=None, fill=SOFT)
    lines = (("", "carbon monoxide, " + ce("CO"), "nickel carbonyl, " + ce("Ni(CO)4")),
             ("what you notice", "a gas, no colour, no smell", "a liquid that turns into vapour"),
             ("fire", "burns easily", "its vapour burns easily"),
             ("breathed in", bold("poisonous"), bold("fatal")),
             ("later harm", "may harm an unborn child", "may harm an unborn child,"),
             ("", "", "suspected of causing cancer"))
    for k, row in enumerate(lines):
        y = top - h * (k + 0.5)
        for j, words in enumerate(row):
            if words:
                say(c, xs[j] + 0.18, y, bold(words) if k == 0 or j == 0 else words, pos="right", color=OTHER if k == 3 and j else "ink")
        if k == 4:     # the last harm of nickel carbonyl goes on in the next row
            continue
        c.segment((xs[0], y - h / 2), (xs[-1], y - h / 2), color="ink" if k == 0 else "light", width=0.9 if k == 0 else 0.7)
    for x in xs[1:-1]:
        c.segment((x, top - 6 * h), (x, top), color="light", width=0.7)
    c.rounded_rect(xs[0], 0.35, xs[-1], 1.25, 0.1, color=OTHER, width=1.1, fill=tint(OTHER, 0.93))
    say(c, 6.73, 0.8, bold("Who may work with them?") + " Only people in a plant or a laboratory built for it.")


@figure("i3-03-valve-of-mond", size=(FULL, 2.0), aspect="auto", kind="apparatus",
        alt="Two drawings of one valve. Left, in the laboratory, the plate lies tight on its seat, hot vapour comes from one side and later hot air from the other. "
            "Right, in the plant, a black crust sits on plate and seat, the plate no longer closes, and gas slips past.")
def valve(c):
    page(c, FULL, 2.0)
    for x0, title, bad in ((0.15, "small, in the laboratory: tight", False), (6.88, "large, in the plant: it leaks", True)):
        panel(c, x0, 0.12, x0 + 6.43, 4.95, title)
        m, y = x0 + 3.0, 2.2
        for s in (-1, 1):                                               # the two walls of the pipe, and the seat
            c.rounded_rect(x0 + 0.4, y + s * 1.0 - 0.09, x0 + 6.03, y + s * 1.0 + 0.09, 0.03, color=METAL, width=0.8, fill=DISC)
            c.polygon([(m - 0.13, y + s * 0.91), (m + 0.13, y + s * 0.91), (m + 0.13, y + s * 0.42), (m - 0.13, y + s * 0.42)], fill=DISC, color=METAL, width=0.9)
        dx = 0.13 + (0.62 if bad else 0.0)
        c.rounded_rect(m + dx, y - 0.6, m + dx + 0.24, y + 0.6, 0.03, color=METAL, width=1.1, fill=tint(METAL, 0.45))
        c.segment((m + dx + 0.24, y), (m + 1.95, y), color=METAL, width=3.2)
        if bad:
            for s in (-1, 1):
                for j in range(8):
                    c.circle((m + 0.18 + 0.04 * math.sin(3 * j), y + s * (0.45 + 0.055 * j)), 0.065, fill=SOOT, color=SOOT, width=0.4)
                    c.circle((m + dx - 0.05 - 0.04 * math.cos(2 * j), y + s * (0.15 + 0.055 * j)), 0.065, fill=SOOT, color=SOOT, width=0.4)
            for s in (-1, 1):
                pts = [(m - 0.9, y + 0.12 * s), (m + 0.1, y + 0.13 * s), (m + 0.36, y + 0.3 * s), (m + 0.46, y + 0.55 * s), (m + 0.62, y + 0.74 * s), (m + 0.95, y + 0.76 * s)]
                c.path(pts, color=HOT, width=1.5)
                c.arrow(pts[-1], (m + 1.6, y + 0.76 * s), color=HOT, width=1.5)
        for s in (-1, 1):
            c.arrow((x0 + 0.5, y + 0.35 * s), (x0 + 1.7, y + 0.35 * s), color=HOT, width=1.6)
            c.arrow((x0 + 6.0, y + 0.35 * s), (x0 + 5.1, y + 0.35 * s), color=AIR, width=1.6)
        say(c, x0 + 0.4, 3.75, bold("first:") + " hot vapour", pos="right", color=HOT)
        say(c, x0 + 6.03, 3.75, bold("then:") + " hot air", pos="left", color=AIR)
        say(c, x0 + 3.2, 0.62, "a black crust on plate and seat" if bad else "plate and seat of nickel, clean")


@figure("i3-03-metal-comes-and-goes", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left a heap with nickel and other metals, right a clean piece of nickel. Above, nickel carbonyl travels as a gas from left to right. Below, carbon monoxide goes back "
            "from right to left. The other metals stay in the heap.")
def travel(c):
    page(c, FULL, 2.2)
    y = 2.6
    panel(c, 0.15, 0.95, 4.15, 4.35, fill=SOFT)
    panel(c, 9.31, 0.95, 13.31, 4.35, fill=SOFT)
    say(c, 2.15, 4.0, bold("into the gas"))
    say(c, 11.31, 4.0, bold("out of the gas"))
    heap = [(0.85 + 0.52 * k, 1.3) for k in range(6)] + [(1.11 + 0.52 * k, 1.75) for k in range(5)] + [(1.37 + 0.52 * k, 2.2) for k in range(4)]
    for k, p in enumerate(heap):
        nickel = k in (0, 3, 7, 9, 12, 14)
        c.circle(p, 0.25, fill=tint(GIFT, 0.55) if nickel else "white", color=GIFT if nickel else SHORE, width=1.1)
    say(c, 2.15, 2.95, "nickel and others", size="small")
    for j in range(3):
        for k in range(5):
            c.circle((10.27 + 0.52 * k, 1.3 + 0.52 * j), 0.25, fill=tint(GIFT, 0.55), color=GIFT, width=1.1)
    say(c, 11.31, 2.95, "nickel only", size="small")
    curl(c, (3.4, 4.55), (10.1, 4.55), 0.45, hue=GIFT, width=1.8)
    curl(c, (10.1, 0.8), (3.4, 0.8), 0.35, hue=METAL, width=1.8)
    say(c, 6.73, 3.95, "nickel travels as " + ce("Ni(CO)4"), color=GIFT)
    for x in (5.6, 6.73, 7.86):
        draw(c, (x, y + 0.35), star("M", FOUR, 1.85), turn=32, tilt=14, scale=0.17, size=1.15, stick=1.2)
    for x, a in ((5.45, 10), (6.52, -15), (7.6, 25)):
        co(c, (x, 1.65), a, far=0.42, r=0.13, signs=False)
    say(c, 6.73, 0.9, "carbon monoxide goes back", color=METAL)


@figure("i3-03-nickel-three-views", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Nickel in three views. Left a thin mirror of metal on a plate of glass, with a face of light. In the middle the molecule Ni(CO)4, a tetrahedron. Right the equation "
            "Ni plus 4 CO in balance with Ni(CO)4.")
def three(c):
    page(c, FULL, 2.3)
    for x0, title in ((0.15, "what you could look at"), (4.63, "the particles"), (9.11, "what chemists write")):
        panel(c, x0, 0.15, x0 + 4.2, 5.65, title)
    # the mirror on a plate of glass
    base = [(0.75, 1.75), (3.3, 1.45), (3.85, 3.9), (1.3, 4.2)]
    c.polygon([(x + 0.1, y - 0.12) for x, y in base], fill=tint("#0E7490", 0.85), color=tint("#0E7490", 0.4), width=0.9)
    c.polygon(base, fill="#B6BFCB", color=EDGE, width=1.0)
    for a, b in ((0.18, 0.3), (0.38, 0.62)):
        p = lambda t, s: (base[0][0] + t * (base[1][0] - base[0][0]) + s * (base[3][0] - base[0][0]),
                          base[0][1] + t * (base[1][1] - base[0][1]) + s * (base[3][1] - base[0][1]))
        c.polygon([p(a, 0.03), p(b, 0.03), p(b + 0.25, 0.97), p(a + 0.25, 0.97)], fill="#E8ECF1", color=None)
    say(c, 2.25, 0.75, "a thin mirror of nickel")
    draw(c, (6.73, 3.05), star("Ni", FOUR, 1.84), turn=32, tilt=14, scale=0.56, letters=("C", "O"), size=1.05)
    say(c, 6.73, 0.75, "nickel and four " + ce("CO"))
    say(c, 11.21, 3.45, ce("Ni") + " $+$ " + ce("4 CO").replace("4 ", r"4\,"), size="large")
    c.arrow((10.75, 2.98), (10.75, 2.35), color="ink", width=1.2)
    c.arrow((11.67, 2.35), (11.67, 2.98), color="ink", width=1.2)
    say(c, 11.21, 1.95, ce("Ni(CO)4"), size="large")
    say(c, 11.21, 0.75, "both ways")


@figure("i3-03-equilibrium-of-four-to-one", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="Left an atom of nickel in the solid and four molecules of carbon monoxide in the gas. Right one molecule of nickel carbonyl. Between them two arrows, one each way. "
            "Four particles of gas on the left, one on the right.")
def balance(c):
    page(c, FULL, 2.0)
    panel(c, 0.15, 0.15, 5.85, 4.9)
    panel(c, 7.6, 0.15, 13.31, 4.9)
    for k in range(9):
        for j in range(2):
            on = (k, j) == (4, 1)
            c.circle((0.62 + 0.57 * k, 0.55 + 0.5 * j), 0.25, fill=tint(GIFT, 0.55) if on else DISC, color=GIFT if on else SHORE, width=1.1)
    for p, a in (((1.0, 3.6), 25), ((2.55, 2.35), -30), ((3.65, 3.75), -10), ((4.6, 2.45), 65)):
        co(c, p, a, r=0.21)
    say(c, 3.0, 4.55, bold("gas: 4 particles"))
    say(c, 0.4, 1.5, "the metal", pos="right", size="small", color="mutedtext")
    for k in range(9):
        for j in range(2):
            if (k, j) != (4, 1):
                c.circle((8.17 + 0.57 * k, 0.55 + 0.5 * j), 0.25, fill=DISC, color=SHORE, width=1.1)
    c.circle((8.17 + 0.57 * 4, 1.05), 0.25, fill="white", color=GIFT, width=1.0, dash="dashed")
    draw(c, (10.45, 2.95), star("Ni", FOUR, 1.84), turn=32, tilt=14, scale=0.4, size=1.1)
    say(c, 10.45, 4.55, bold("gas: 1 particle"))
    c.arrow((6.1, 2.85), (7.35, 2.85), color="ink", width=1.5)
    c.arrow((7.35, 2.45), (6.1, 2.45), color="ink", width=1.5)


@figure("i3-03-check-what-mond-saw", size=(FULL, 1.3), aspect="auto", kind="story",
        alt="Four notes. A: the grease in the valve has charred. B: on the valve sits a black crust, and it has carbon in it. C: the carbon comes from the carbon monoxide "
            "in the gas. D: the gas has carried soot out of the kiln.")
def notes(c):
    page(c, FULL, 1.3)
    words = (("A", ("The grease in", "the valve has", "charred.")), ("B", ("On the valve sits", "a black crust with", "carbon in it.")),
             ("C", ("The carbon comes", "from the carbon", "monoxide.")), ("D", ("The gas has", "carried soot out", "of the kiln.")))
    for k, (name, lines) in enumerate(words):
        x = 0.2 + 3.32 * k
        c.polygon([(x, 0.12), (x + 3.08, 0.12), (x + 3.08, 2.7), (x + 2.6, 3.18), (x, 3.18)], fill="#FFFBEB", color="#B45309", width=1.0)
        c.path([(x + 2.6, 3.18), (x + 2.6, 2.7), (x + 3.08, 2.7)], color="#B45309", width=0.9)
        say(c, x + 0.25, 2.75, bold(name), pos="right", size="large")
        for j, w in enumerate(lines):
            say(c, x + 0.25, 1.95 - 0.56 * j, w, pos="right")
