"""I1, Chapter 3, Section 4: the map of chlorine in acid and in base, the share of the acid, and the label of a bottle."""

import numpy as np
from _i1_03 import (ACID, BASE, FINE, G, GOLD, MAPS, PULL, PUSH, WRONG, bottle, card, frame, height, lines, near,
                    page, tex, tint, trace)

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PKA = 1000 * (G["ClO-(aq)"] - G["HClO(aq)"]) / (8.314462 * 298.15 * np.log(10))
near(PKA, 7.55, 2)


def acid_share(ph_value):
    """The percent of HClO beside its ion."""
    return 100 / (1 + 10 ** (ph_value - 7.55))


@figure("i1-03-acid-and-base-maps", size=(FULL, 3.1), panels=2, kind="graph",
        alt="Two frames. In the wide one the map of chlorine at pH 0 climbs from -1.360 at chloride to 9.742 volts at "
            "perchlorate, and the dashed map at pH 14 ends at 3.119. In the small one only the three points at -1, 0 and +1: "
            "the step to the right of chlorine rises 1.630 volts at pH 0 and 0.420 at pH 14.")
def acid_and_base_maps(wide, near_zero):
    for c, w in ((wide, 7.6), (near_zero, 5.6)):
        c.view(0, w, 0, 7.6)
    f = frame(wide, (1.05, 0.95, 7.3, 7.1), (-1.6, 7.6), (-2, 10.8), range(-2, 11, 2), (-1, 0, 1, 3, 5, 7))
    for medium, colour, dash in (("base", BASE, "dashed"), ("acid", ACID, "solid")):
        pts = [(z, h) for z, _, h in MAPS["Cl", medium]]
        trace(f, pts, color=colour, dash=dash)
        for z, h in pts:
            f.c.point(f(z, h), r=2.6, color=colour)
    near(height("Cl", "acid", 7), 9.742), near(height("Cl", "base", 7), 3.119)
    wide.label(f(4.3, 7.9), r"\text{pH 0}", pos="center", color=ACID)
    wide.label(f(5.6, 0.75), r"\text{pH 14}", pos="center", color=BASE)
    g = frame(near_zero, (1.05, 0.95, 5.4, 7.1), (-1.45, 1.6), (-1.7, 2.1), (-1, 0, 1, 2), (-1, 0, 1))
    for medium, colour, dash, v in (("base", BASE, "dashed", 0.420), ("acid", ACID, "solid", 1.630)):
        pts = [(z, h) for z, _, h in MAPS["Cl", medium] if z <= 1]
        trace(g, pts, color=colour, dash=dash, width=2.0)
        near(pts[-1][1], v)
        near_zero.point(g(1, pts[-1][1]), r=3.0, color=colour)
        near_zero.label(g(1, pts[-1][1]), f"{v:.3f}", pos="above left" if medium == "acid" else "below right", gap=4, size=FINE, color=colour)
    near_zero.point(g(-1, pts[0][1]), r=3.0, color="ink")
    near_zero.point(g(0, 0), r=3.0, color="ink")
    near_zero.label(g(-1, pts[0][1]), tex("Cl-"), pos="above left", gap=3, size=FINE)
    near_zero.label(g(0, 0), tex("Cl2"), pos="above left", gap=3, size=FINE)
    near_zero.label(g(0.1, 1.72), tex("HClO"), pos="center", size=FINE, color=ACID)
    near_zero.label(g(1, 0.42), tex("ClO-"), pos="above", gap=5, size=FINE, color=BASE)


def share_frame(c, box):
    f = ph.Frame(c, (4, 11), (0, 100), box=box)
    f.axes(r"\text{pH}", r"\text{share}", "", r"\%", xticks=range(4, 12), yticks=range(0, 101, 20))
    return f


@figure("i1-03-hypochlorite-share", size=(0.95 * FULL, 2.75), kind="graph",
        alt="Two curves against the pH from 4 to 11. The share of the acid HClO falls from 100 percent, passes 97 percent at pH "
            "6, and 3 percent at pH 9. The share of the ion ClO- rises as its mirror image. They cross at pH 7.55, where both "
            "are 50 percent.")
def hypochlorite_share(c):
    page(c, 0.95 * FULL, 2.75)
    f = share_frame(c, (1.4, 1.0, 11.9, 6.2))
    xs = np.linspace(4, 11, 240)
    c.path([f(x, 100 - acid_share(x)) for x in xs], color=BASE, width=2.0, dash="dashed")
    c.path([f(x, acid_share(x)) for x in xs], color=ACID, width=2.0)
    c.path([f(7.55, 0), f(7.55, 50)], color="muted", width=0.9)
    c.point(f(7.55, 50), r=3.0, color="ink")
    c.label(f(7.55, 50), r"7.55", pos="right", gap=8, size=FINE)
    c.label(f(4.9, 90), tex("HClO"), pos="center", color=ACID)
    c.label(f(10.2, 90), tex("ClO-"), pos="center", color=BASE)
    for x, printed, side in ((6, 97, "below left"), (9, 3, "above right")):
        c.point(f(x, acid_share(x)), r=2.8, color=ACID)
        c.label(f(x, acid_share(x)), near(acid_share(x), printed, 0) + r"\,\%", pos=side, gap=4, size=FINE)


@figure("i1-03-swimming-pool-window", size=(0.95 * FULL, 2.75), kind="graph",
        alt="The curve of hypochlorous acid against the pH. A band from pH 7.2 to 7.8 is marked as the rule for a public pool. "
            "The curve enters the band at 69 percent and leaves it at 36 percent.")
def swimming_pool_window(c):
    page(c, 0.95 * FULL, 2.75)
    f = share_frame(c, (1.4, 1.0, 11.9, 6.2))
    c.polygon([f(7.2, 0), f(7.8, 0), f(7.8, 100), f(7.2, 100)], fill=tint(GOLD, 0.55), color="muted", width=0.8)
    c.path([f(x, acid_share(x)) for x in np.linspace(4, 11, 240)], color=ACID, width=2.0)
    for x, printed, side in ((7.2, 69, "left"), (7.8, 36, "right")):
        c.point(f(x, acid_share(x)), r=3.0, color=PUSH)
        c.label(f(x, acid_share(x)), near(acid_share(x), printed, 0) + r"\,\%", pos=side, gap=6)
        c.label(f(x, 100), f"{x}", pos="above left" if x < 7.5 else "above right", gap=2, size=FINE)
    c.label(f(4.9, 88), tex("HClO"), pos="center", color=ACID)
    lines(c, f(8.5, 0)[0], f(0, 82)[1], ("the rule for a public", "pool in California"))
    c.path([(f(8.45, 0)[0], f(0, 80)[1]), (f(7.8, 0)[0], f(0, 80)[1])], width=0.7, color="muted")


@figure("i1-03-why-the-label-warns", size=(FULL, 2.5), kind="drawing",
        alt="A reaction arrow. On its left hypochlorous acid and chloride, marked as already in bleach, and a hydrogen ion, "
            "marked as brought by an acid. On its right chlorine, marked as a gas that attacks eyes and lungs, and water. "
            "Under the arrow in red: Never mix.")
def why_the_label_warns(c):
    page(c, FULL, 2.5)
    y = 3.6
    c.rounded_rect(0.1, 1.75, 4.15, 5.2, 0.15, fill=tint(PULL, 0.88), color=PULL, width=0.9)
    c.rounded_rect(4.75, 1.75, 7.05, 5.2, 0.15, fill=tint(PUSH, 0.85), color=PUSH, width=0.9)
    c.rounded_rect(9.0, 1.75, 11.55, 5.2, 0.15, fill="#E6EFB8", color="#6B7A1E", width=0.9)
    for x, s in ((1.15, "HClO"), (3.2, "Cl-"), (5.9, "H+"), (10.28, "Cl2"), (12.75, "H2O")):
        c.label((x, y), tex(s), pos="center", size="Large")
    for x in (2.2, 4.45, 11.9):
        c.label((x, y), "+", pos="center", size="Large")
    c.arrow((7.3, y), (8.75, y), width=2.4)
    c.text((2.12, 4.75), "already in bleach", size=FINE)
    c.text((5.9, 4.75), "from an acid", size=FINE)
    c.text((10.28, 4.75), "a gas", size=FINE)
    c.text((10.28, 2.6), "attacks eyes", size=FINE)
    c.text((10.28, 2.15), "and lungs", size=FINE)
    c.rounded_rect(4.1, 0.2, 9.4, 1.2, 0.12, fill="white", color=WRONG, width=2.0)
    c.text((6.75, 0.7), "Never mix the two.", color=WRONG)


@figure("i1-03-accident-in-a-kitchen", size=(FULL, 3.3), kind="drawing",
        alt="Two rows of four cards. A restaurant in New Jersey: a product against limescale is in the dishwasher; a bleach comes "
            "into the same machine; somebody opens the door and fumes come out; the worker, who has asthma, dies. A pool in "
            "California: the water stops at night; the two feeds run on; in the afternoon the pump starts; chlorine gas, 34 ill.")
def accident(c):
    page(c, FULL, 3.3)
    rows = (("New Jersey, a restaurant", PULL, (("A product against", "limescale is in", "the dishwasher."), ("Bleach comes into", "the same machine."),
                                               ("The door is opened.", "Fumes come out."), ("The worker has", "asthma, and dies."))),
            ("California, a public pool, June 2015", BASE, (("At night the", "water stops."), ("The feeds of", "hypochlorite and of", "acid run on."),
                                                            ("In the afternoon the", "pump starts again."), ("Chlorine gas comes", "out. 34 people ill,", "17 in a hospital."))))
    for i, (name, colour, cards) in enumerate(rows):
        top = 8.05 - 4.15 * i
        c.text((0.1, top), name, pos="right", gap=0, color=colour)
        for j, words in enumerate(cards):
            x = 0.1 + 3.36 * j
            last = j == 3
            card(c, x, top - 3.0, x + 3.0, top - 0.45, fill=tint(WRONG if last else colour, 0.9), color=WRONG if last else colour, width=1.1)
            c.label((x + 0.3, top - 0.88), str(j + 1), pos="center", size=FINE)
            for k, row in enumerate(words):
                c.text((x + 1.5, top - 1.4 - 0.48 * k), row, size=FINE)
            if j:
                c.arrow((x - 0.34, top - 1.72), (x - 0.02, top - 1.72), width=1.4)


@figure("i1-03-check-label-and-map", size=(FULL, 2.5), kind="drawing",
        alt="Three labels with invented names. ONE, white day: chlorine bleach, contains sodium hypochlorite. TWO, clear tap: "
            "descaler, contains an acid. THREE, bright pane: cleaner for windows, contains ammonia. On each: do not use "
            "together with other products.")
def label_and_map(c):
    page(c, FULL, 2.5)
    for i, (n, name, what, inside, colour, cap) in enumerate((
            ("1", "WHITE DAY", "chlorine bleach", ("contains sodium", "hypochlorite"), "#BFD8EE", "#1F5FA8"),
            ("2", "CLEAR TAP", "descaler", ("contains", "an acid"), "#F3D9C4", "#B3261E"),
            ("3", "BRIGHT PANE", "window cleaner", ("contains", "ammonia"), "#CDE7D2", "#2F6B3A"))):
        x = 0.1 + 4.52 * i
        card(c, x, 0.2, x + 4.2, 6.1, width=1.0)
        c.rounded_rect(x, 5.15, x + 4.2, 6.1, 0.14, fill=colour, width=1.0)
        c.text((x + 2.35, 5.62), name, size=FINE)
        c.circle((x + 0.45, 5.62), 0.28, fill="white", width=0.8)
        c.label((x + 0.45, 5.62), n, pos="center", size=FINE)
        bottle(c, x + 0.25, 2.3, 0.95, 2.55, colour, cap)
        c.text((x + 2.75, 4.55), what, size=FINE)
        for k, row in enumerate(inside):
            c.text((x + 2.75, 3.75 - 0.48 * k), row, size=FINE)
        c.polygon([(x + 0.15, 0.4), (x + 4.05, 0.4), (x + 4.05, 1.95), (x + 0.15, 1.95)], fill="#FFF3BF", color=WRONG, width=0.9)
        for k, row in enumerate(("Do not use together", "with other products.")):
            c.text((x + 2.1, 1.45 - 0.52 * k), row, size=FINE)
