"""F4, Chapter 7, fig:arr-problem-mend. Four steps with one fault each, for the problem arr-mend-four."""

from _f4_arrows import INK, arrow, bent
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 3.0


def dots(c, x, y, up):
    for s in (0.07, -0.07):
        c.point((x, y + s) if up else (x + s, y), color="ink", r=1.0)


@figure("f4-07-problem-mend-the-step", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four steps. A: ammonia and a proton, with one arrow from the proton to the lone pair. B: water and hydrogen chloride, with "
            "one arrow from a lone pair of water to the hydrogen atom, and no second arrow. C: ammonia and the oxonium ion; the first "
            "arrow is right, and the second goes from the O-H bond to the hydrogen atom. D: the bond of carbon and bromine opens with "
            "one right arrow; behind the plain arrow stand the ion of carbon with a plus sign, and bromine with four lone pairs "
            "and no charge.")
def problem_mend_the_step(c):
    page(c, FULL, H)
    c.segment((6.73, 0.2), (6.73, 7.4), color="light", width=0.8)
    c.segment((0.2, 3.85), (13.2, 3.85), color="light", width=0.8)
    for name, x, y in (("A", 0.3, 7.15), ("B", 7.05, 7.15), ("C", 0.3, 3.35), ("D", 7.05, 3.35)):
        c.text((x, y), name, pos="center", color="muted")
    let = molecules._letters

    y = 5.3                                                     # A: the tail at the proton
    let(c, (1.9, y), "N", 3, "left")
    dots(c, 2.2, y, True)
    let(c, (4.6, y), "H")
    c.label((4.88, y + 0.22), "+", pos="center")
    bent(c, (4.4, y + 0.22), (2.32, y + 0.2), -0.6, INK)

    x = 8.6                                                     # B: the second arrow is missing
    let(c, (x, y), "O", 2, "left")
    dots(c, x, y + 0.3, False)
    dots(c, x + 0.32, y, True)
    let(c, (x + 2.1, y), "H")
    c.segment((x + 2.3, y), (x + 3.05, y), width=0.8)
    let(c, (x + 3.35, y), "Cl")
    for px, py, up in ((3.35, 0.3, False), (3.35, -0.3, False), (3.75, 0, True)):
        dots(c, x + px, y + py, up)
    bent(c, (x + 0.42, y + 0.15), (x + 1.95, y + 0.24), 0.45, INK)

    y = 1.6                                                     # C: the second head at the wrong atom
    let(c, (1.7, y), "N", 3, "left")
    dots(c, 2.0, y, True)
    let(c, (3.75, y), "H")
    c.segment((3.95, y), (4.75, y), width=0.8)
    let(c, (4.97, y), "O", 2, "right")
    c.label((5.05, y + 0.5), "+", pos="center")
    dots(c, 4.9, y - 0.32, False)
    bent(c, (2.12, y + 0.13), (3.6, y + 0.24), 0.45, INK)
    bent(c, (4.4, y - 0.1), (3.78, y - 0.3), 0.7, INK)

    x = 8.3                                                     # D: a charge is lost
    let(c, (x, y), "C")
    for dx, dy, side in ((-1, 0, "left"), (0, 1, "right"), (0, -1, "right")):
        c.segment((x + 0.2 * dx, y + 0.22 * dy), (x + 0.62 * dx, y + 0.62 * dy), width=0.8)
        let(c, (x + 0.85 * dx, y + 0.85 * dy), "C", 3, side)
    c.segment((x + 0.2, y), (x + 0.75, y), width=0.8)
    let(c, (x + 1.05, y), "Br")
    for px, py, up in ((1.05, 0.3, False), (1.05, -0.3, False), (1.45, 0, True)):
        dots(c, x + px, y + py, up)
    bent(c, (x + 0.48, y + 0.1), (x + 0.92, y + 0.42), 0.35, INK)
    arrow(c, "one-way", (x + 1.75, y), 0.6)
    c.label((x + 2.45, y), r"\mathrm{(CH_3)_3C^+}", pos="right", gap=0)
    z = x + 4.55
    let(c, (z, y), "Br")
    for px, py, up in ((0, 0.3, False), (0, -0.3, False), (0.38, 0, True), (-0.36, 0, True)):
        dots(c, z + px, y + py, up)
