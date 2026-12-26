"""B2, Chapter 2: two reactions that share nothing, a shared molecule, a neighbour that pulls, and the two ways beside each other."""

from _b2 import PHOSPHATE, adp, atp, phosphate
from _b2_02 import (
    FULL, GREY, INK, LAST, PRODUCT, REST, RIGHT, START, THIRD, WARM, WRONG, Plot, ball, beaker, card, cross, figure, math, near, page, rect, tint, words,
)


@figure("b2-02-two-side-by-side", size=(FULL, 2.6), kind="drawing",
        alt="A beaker with two reactions. Left: ATP and water turn into ADP and phosphate, and three wavy lines of heat go up. Right: glutamate and ammonia with an arrow to glutamine that is crossed out. Between them is a dashed line and the words: no shared molecule.")
def beside(c):
    page(c, FULL, 2.6)
    beaker(c, 0.7, 0.35, 12.0, 5.6, 4.6)
    c.segment((6.7, 0.6), (6.7, 4.7), color=GREY, width=1.0, dash="dashed")
    atp(c, 1.7, 3.6)
    words(c, 2.55, 3.6, "+")
    words(c, 3.4, 3.6, "water")
    c.arrow((3.1, 3.05), (3.1, 2.15), color=INK, width=1.8)
    adp(c, 2.3, 1.5)
    words(c, 3.15, 1.5, "+")
    phosphate(c, 3.85, 1.6, 0.13)
    for k in range(3):
        x = 4.75 + 0.45 * k
        c.path([(x + 0.09 * math.sin(6.0 * t / 10), 1.3 + 0.12 * t) for t in range(21)], color=WRONG, width=1.4)
    words(c, 5.2, 0.9, "heat", WRONG)
    words(c, 9.7, 3.85, "glutamate + ammonia")
    c.arrow((9.7, 3.4), (9.7, 2.0), color=GREY, width=1.8)
    cross(c, 9.7, 2.75, 0.24, width=2.4)
    words(c, 9.7, 1.5, "glutamine")
    words(c, 9.7, 0.9, "nothing happens", GREY)
    words(c, 6.7, 5.45, "one beaker, no shared molecule")


def end(c, x, y, last):
    """The end of glutamate that changes: the chain as a box, a carbon with a double bond to O, and last: O, OP or N."""
    card(c, x - 1.15, y - 0.42, x + 0.55, y + 0.42, START, tint(START, 0.85), 1.2)
    words(c, x - 0.3, y, "chain", START)
    a = (x + 1.3, y)
    c.segment((x + 0.55, y), (a[0] - 0.18, y), color=INK, width=1.3)
    words(c, *a, "C")
    for s in (-0.05, 0.05):
        c.segment((a[0] + s, y + 0.24), (a[0] + s, y + 0.62), color=INK, width=1.2)
    words(c, a[0], y + 0.88, "O")
    c.segment((a[0] + 0.17, y), (a[0] + 0.55, y), color=INK, width=1.3)
    if last == "O":
        words(c, a[0] + 0.62, y, r"$\mathrm{O^-}$", pos="right")
    elif last == "N":
        words(c, a[0] + 0.62, y, r"$\mathrm{NH_2}$", PRODUCT, pos="right")
    else:
        words(c, a[0] + 0.74, y, "O")
        c.segment((a[0] + 0.92, y), (a[0] + 1.22, y), color=INK, width=1.3)
        phosphate(c, a[0] + 1.36, y, 0.14, "")


@figure("b2-02-shared-molecule", size=(FULL, 3.4), kind="mechanism",
        alt="Three molecules under each other. Glutamate: a chain with a carbon that has a double bond to oxygen and an O minus. In step 1 ATP turns into ADP, and the phosphate sits on this oxygen: glutamyl phosphate, in a frame. In step 2 ammonia comes and phosphate leaves: glutamine, with NH2 at this carbon.")
def shared(c):
    page(c, FULL, 3.4)
    ys = (7.35, 4.2, 1.05)
    for y, name, last, ink in zip(ys, ("glutamate", "glutamyl phosphate", "glutamine"), "OPN", (INK, PHOSPHATE, INK), strict=True):
        end(c, 5.6, y, last)
        words(c, 9.2, y, name, ink, pos="right")
    c.rounded_rect(4.1, 3.5, 13.0, 5.4, 0.2, color=PHOSPHATE, width=1.8)
    words(c, 12.8, 5.05, "shared by both steps", PHOSPHATE, pos="left")
    for n, (a, b) in enumerate(((6.7, 5.5), (3.4, 2.4))):
        c.arrow((6.3, a), (6.3, b), color=INK, width=2.0)
        words(c, 6.55, (a + b) / 2, f"step {n + 1}", pos="right")
        m = (a + b) / 2 - 0.28 * n                  # below the frame
        c.path([(3.0 + 3.25 * math.sin(math.radians(t)), m + 0.62 * math.cos(math.radians(t))) for t in range(0, 171, 5)], color=GREY, width=1.3)
        t0, t1 = math.radians(168), math.radians(180)
        c.arrow((3.0 + 3.25 * math.sin(t0), m + 0.62 * math.cos(t0)), (3.0 + 3.25 * math.sin(t1), m + 0.62 * math.cos(t1)), color=GREY, width=1.3)
    atp(c, 2.4, 6.85, 0.34)
    adp(c, 2.4, 5.5, 0.34)
    words(c, 2.85, 3.24, r"ammonia, $\mathrm{NH_3}$", PRODUCT, pos="left")
    phosphate(c, 2.55, 2.0, 0.14, "")
    words(c, 2.3, 2.0, "phosphate", PHOSPHATE, pos="left")


@figure("b2-02-neighbour-pulls", size=(FULL, 3.1), kind="particles",
        alt="Two rows. Above, without the neighbour: nine molecules of A, three of B, and arrows of the same length in both directions. The way to C is closed. Below, with the neighbour: nine of A, one of B, five of C. A long arrow goes from A to B, a tiny one goes back, and a long one goes from B to C.")
def neighbour(c):
    page(c, FULL, 3.1)
    for n, (b, d) in enumerate(((3, 0), (1, 5))):
        y = 5.55 - 3.65 * n
        for x, name, ink in ((2.0, "A", START), (6.7, "B", PRODUCT), (11.4, "C", THIRD)):
            card(c, x - 1.15, y - 1.0, x + 1.15, y + 1.0, ink, tint(ink, 0.95), 1.2)
            words(c, x, y + 1.28, name, ink)
        for k in range(9):
            ball(c, 1.4 + 0.6 * (k % 3), y + 0.6 - 0.6 * (k // 3), START)
        for k in range(b):
            ball(c, 6.7 + 0.6 * (k - (b - 1) / 2), y, PRODUCT)
        for k in range(d):
            ball(c, 11.1 + 0.6 * (k % 2), y + 0.6 - 0.6 * (k // 2), THIRD)
        c.arrow((3.4, y + 0.18), (5.3, y + 0.18), color=INK, width=2.0)
        if n == 0:
            c.arrow((5.3, y - 0.22), (3.4, y - 0.22), color=INK, width=2.0)
            c.segment((9.05, y - 0.75), (9.05, y + 0.75), color=GREY, width=4.0)
            words(c, 4.35, y - 0.75, "as many back", GREY)
        else:
            c.arrow((4.75, y - 0.22), (4.15, y - 0.22), color=GREY, width=1.0)
            c.arrow((8.1, y), (10.0, y), color=INK, width=2.0)
            words(c, 4.35, y - 0.75, "few back", GREY)
    words(c, 6.7, 7.45, "the neighbour is missing: at rest", REST)
    words(c, 6.7, 0.35, "the neighbour takes B away: it runs", RIGHT)


HILLS = (-4.0, 12.0, -14.0)


@figure("b2-02-pull-and-push", size=(FULL, 3.4), kind="graph",
        alt="Two plots under each other for A, B, C and D. Above, the standard values: minus 4 to B, plus 12 to C, minus 14 to D. Below, on a scale of logarithms from 0.001 to 10 millimoles per litre, the concentrations: A 1, B 1.5, C 0.0044, D 0.31. Each step has minus 3 kilojoules per mole.")
def pull(c):
    page(c, FULL, 3.4)
    names, inks = "ABCD", (START, PRODUCT, THIRD, LAST)
    p = Plot(c, (1.6, 5.0, 12.9, 7.75), (0, 4), (-8, 10))
    p.axes((), (-5, 0, 5), "", "table: standard value, kJ/mol", bottom=False)
    level, conc = [0.0], [1.0]
    for g in HILLS:
        level.append(level[-1] + g)
        conc.append(conc[-1] * math.exp((-3 - g) / WARM))
    for want, got, d in zip((1.5, 0.0044, 0.31), conc[1:], (1, 4, 2), strict=True):
        near(got, want, d)
    p.level(0, width=0.6)
    for k in range(4):
        p.points([k + 0.2, k + 0.8], [level[k]] * 2, inks[k], 3.0)
        p.text(k + 0.5, level[k] + 1.7, names[k], inks[k])
        if k < 3:
            c.arrow(p.at(k + 0.83, level[k]), p.at(k + 1.17, level[k + 1]), color=WRONG if HILLS[k] > 0 else GREY, width=1.5)
    q = Plot(c, (1.6, 0.75, 12.9, 3.85), (0, 4), (0.001, 10), logy=True)
    q.axes((), (0.001, 0.01, 0.1, 1, 10), "", "cell: concentration, mmol/L", fy="{:g}")
    for k in range(4):
        a, b = q.at(k + 0.3, 0.001), q.at(k + 0.7, conc[k])
        rect(c, a[0], a[1], b[0], b[1], tint(inks[k], 0.45), inks[k], 0.9)
        words(c, (a[0] + b[0]) / 2, b[1] + 0.26, ("1.0", "1.5", "0.0044", "0.31")[k], inks[k])
        words(c, (a[0] + b[0]) / 2, 0.42, names[k], inks[k])
        if k < 3:
            u = q.at(k + 1, 1)[0]
            words(c, u, 3.55, "$-$3", RIGHT)


@figure("b2-02-partner-or-pull", size=(FULL, 3.0), kind="drawing",
        alt="Two columns. Partner: X with a phosphate goes on to Y. The reaction changes, the constant is another one, both steps share a molecule, and ATP is one example. Pull: X goes to Y, and Y is carried off to Z. The mixture changes, the constant is the same, nothing is given, and step 4 of glycolysis is an example.")
def two(c):
    page(c, FULL, 3.0)
    for n, (name, ink) in enumerate((("a partner", LAST), ("a pull", RIGHT))):
        x = 3.0 + 5.25 * n
        card(c, x, 0.15, x + 5.05, 7.35, ink, tint(ink, 0.95), 1.4)
        words(c, x + 2.52, 6.85, name, ink, size="Large")
        for k, said in enumerate("XXY" if n == 0 else "XYZ"):
            u = x + 0.8 + 1.65 * k
            c.circle((u, 5.55), 0.34, fill="white", color=INK, width=1.3)
            words(c, u, 5.55, said)
            if k < 2:
                c.arrow((u + (0.72 if n == 0 and k == 1 else 0.45), 5.55), (u + 1.2, 5.55), color=INK, width=1.8 if n == 0 or k == 0 else 3.0)
        if n == 0:
            phosphate(c, x + 0.8 + 1.65 + 0.48, 5.55, 0.14, "")
    rows = (("what changes", "the reaction", "the mixture"), ("the constant $K'$", "another one", "stays"), ("what they share", "a molecule", "only the product"),
            ("example", "ATP, glutamine", "step 4 of glycolysis"))
    for k, (a, b, d) in enumerate(rows):
        y = 4.2 - 1.05 * k
        words(c, 0.1, y, a, GREY, pos="right")
        words(c, 5.52, y, b)
        words(c, 10.77, y, d)
        if k:
            c.segment((0.1, y + 0.52), (13.2, y + 0.52), color="#D5D9DE", width=0.6)


@figure("b2-02-check-partner-or-pull", size=(FULL, 2.9), kind="drawing",
        alt="Four cards. One: X and ATP give X-P and ADP, then X-P gives Y and phosphate. Two: X turns into Y, and the next enzyme turns Y into Z at once. Three: X turns into Y, and beside it ATP reacts with water. Four: W-Z and X give XZ and W, then XZ gives Y and Z.")
def stories(c):
    page(c, FULL, 2.9)
    said = ((r"X + ATP $\rightarrow$ X-P + ADP", r"X-P $\rightarrow$ Y + phosphate"),
            (r"X $\rightleftharpoons$ Y", r"Y $\rightarrow$ Z, fast"),
            (r"X $\rightleftharpoons$ Y", "beside it: ATP + water"),
            (r"WZ + X $\rightarrow$ XZ + W", r"XZ $\rightarrow$ Y + Z"))
    for n, (a, b) in enumerate(said):
        x, y = 0.2 + 6.6 * (n % 2), 3.85 - 3.4 * (n // 2)
        card(c, x, y, x + 6.4, y + 3.15, GREY, tint(GREY, 0.95), 1.2)
        words(c, x + 0.45, y + 2.7, str(n + 1), size="Large")
        words(c, x + 3.4, y + 1.95, a)
        words(c, x + 3.4, y + 1.05, b)
