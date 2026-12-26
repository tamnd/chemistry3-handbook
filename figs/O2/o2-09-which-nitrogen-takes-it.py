"""O2, Chapter 9, fig:bnz-which-nitrogen. Three rings with a proton, and the pKa of each (wikipediapyridine2026, wikipediaimidazole2026, wikipediapyrrole2026)."""

from _o2_09 import BRICK, OUT, WRONG, bar, charge, out, page, sticks, words

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-09-which-nitrogen-takes-it", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three rings that have taken a proton, each with a bar for its p K a. Pyridine with the proton on the nitrogen atom: 5.23. Imidazole with the proton on the second nitrogen atom: 6.95. "
            "Pyrrole with the proton on the carbon atom beside the nitrogen atom: minus 3.8, and its bar goes down.")
def three(c):
    page(c, FULL, H)
    zero, u = 2.45, 0.35
    c.path([(0.2, zero), (13.25, zero)], color="muted", width=0.9)
    words(c, 0.25, zero - 0.35, r"$\mathrm{p}K_\mathrm{a}$", "muted", "right")
    rows = ((0.3, "pyridine", 5.23, "$5.23$", BRICK), (4.8, "imidazole", 6.95, "$6.95$", BRICK), (9.3, "pyrrole", -3.8, "$-3.8$", OUT))
    for x, name, v, text, colour in rows:
        b = x + 3.4
        bar(c, b, zero, zero + u * v, 0.75, colour)
        words(c, b, zero + u * v + (0.28 if v > 0 else -0.3), text, colour)
        words(c, x + 1.45, 0.4, name)
        m, y = x + 1.45, 4.1
        if name == "pyridine":
            p = sticks(c, m, y, 6, (0, 2, 4), {0: "N"}, 0.85, width=1.3)
            charge(c, p[0][0] + 0.38, p[0][1] + 0.2, "+")
            out(c, p[0], (m, y), "H", 0.45, WRONG, cut=0.2)
        elif name == "imidazole":
            p = sticks(c, m, y, 5, (0, 2), {1: "N", 4: "N"}, 0.95, width=1.3)
            charge(c, p[1][0] + 0.2, p[1][1] - 0.38, "+")
            out(c, p[1], (m, y), "H", 0.45, WRONG, cut=0.2)
            out(c, p[4], (m, y), "H", 0.45, cut=0.2)
        else:
            p = sticks(c, m, y, 5, (2, 4), {0: "N"}, 0.95, width=1.3)
            charge(c, p[0][0] - 0.38, p[0][1] + 0.2, "+")
            out(c, p[0], (m, y), "H", 0.45, cut=0.2)
            out(c, p[1], (m, y), "H", 0.45, WRONG, turn=35)
            out(c, p[1], (m, y), "H", 0.45, turn=-35)
