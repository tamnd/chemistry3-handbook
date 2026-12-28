"""T4, Chapter 12, Section 4. The two rings of the carbonylation, with the count of electrons at the metal."""

import math

from _t4_12 import FULL, IODINE, MARK, NEWBOND, RIGHT, arrow, figure, page, tint, words

H = 3.6


def bow(c, mid, r, a, b, ink, width=1.8):
    """An arrow along a circle from the angle a to the angle b, clockwise."""
    n = 24
    c.path([(mid[0] + r * math.cos(math.radians(a + (b - a) * i / n)), mid[1] + r * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)], color=ink, width=width, arrow="->")


@figure("t4-12-ring-of-carbonylation", size=(FULL, H), kind="mechanism",
        alt="Two rings. The large ring has four states of the rhodium with the numbers 16, 18, 16 and 18 in circles. Step 1: methyl iodide comes in. Step 2: the methyl group moves over. Step 3: carbon monoxide comes in. Step 4: acetyl iodide leaves. The small ring on the left is the iodine: acetyl iodide with water gives acetic acid and hydrogen iodide, and hydrogen iodide with methanol gives methyl iodide and water.")
def way(c):
    page(c, FULL, H)
    m, r = (9.1, 4.45), 2.6
    states = ((180, "16", r"$[\mathrm{Rh(CO)_2I_2}]^-$"), (90, "18", r"$[\mathrm{Rh(CH_3)(CO)_2I_3}]^-$"), (0, "16", r"$[\mathrm{Rh(CH_3CO)(CO)I_3}]^-$"), (-90, "18", r"$[\mathrm{Rh(CH_3CO)(CO)_2I_3}]^-$"))
    for a, n, name in states:
        p = (m[0] + r * math.cos(math.radians(a)), m[1] + r * math.sin(math.radians(a)))
        full = n == "18"
        c.circle(p, 0.42, color=RIGHT, width=2.0, fill=tint(RIGHT, 0.25 if full else 0.85))
        c.text(p, n, pos="center", color="white" if full else "ink", gap=0)
        if a == 180:
            words(c, p[0] + 0.5, p[1] + 0.35, name, pos="right")
        elif a == 0:
            words(c, p[0] - 0.5, p[1] - 0.4, name, pos="left")
        else:
            words(c, p[0], p[1] + (0.75 if a > 0 else -0.75), name)
    for a, k in ((168, 1), (78, 2), (-12, 3), (-102, 4)):
        bow(c, m, r, a, a - 66, RIGHT, 2.0)
        b = math.radians(a - 33)
        q = (m[0] + 0.72 * r * math.cos(b), m[1] + 0.72 * r * math.sin(b))
        words(c, *q, f"step {k}", colour=RIGHT)
    words(c, 11.35, 6.75, ["the methyl group", "moves over"], pos="right", colour=NEWBOND)
    arrow(c, [(12.6, 1.55), (11.25, 2.4)], colour="ink", width=1.6)
    words(c, 12.75, 1.3, r"$\mathrm{CO}$")

    s, q = (3.35, 4.45), 1.75                                            # the small ring
    for a, name, dx, dy in ((38, r"$\mathrm{CH_3I}$", 0.4, 0.62), (-38, r"$\mathrm{CH_3COI}$", 0.5, -0.62), (180, r"$\mathrm{HI}$", 0.4, 0)):
        p = (s[0] + q * math.cos(math.radians(a)), s[1] + q * math.sin(math.radians(a)))
        c.circle(p, 0.1, color=IODINE, width=1.2, fill=IODINE)
        words(c, p[0] + dx, p[1] + dy, name, colour=IODINE)
    bow(c, s, q, 172, 46, IODINE)
    bow(c, s, q, -46, -172, IODINE)
    arrow(c, [(s[0] + q * 0.788 + 0.25, s[1] + q * 0.616 + 0.1), (6.95, 6.1)], colour=IODINE, width=1.6)
    arrow(c, [(6.95, 2.8), (s[0] + q * 0.788 + 0.25, s[1] - q * 0.616 - 0.05)], colour=IODINE, width=1.6)
    c.path([(1.3, 7.3), (2.0, 6.3), (3.1, 6.3), (3.6, 7.3)], smooth=True, color="ink", width=1.4, arrow="->")
    words(c, 1.2, 7.7, r"$\mathrm{CH_3OH}$")
    words(c, 3.7, 7.7, r"$\mathrm{H_2O}$")
    c.path([(3.6, 1.6), (3.1, 2.6), (2.0, 2.6), (1.3, 1.6)], smooth=True, color="ink", width=1.4, arrow="->")
    words(c, 3.7, 1.2, r"$\mathrm{H_2O}$")
    words(c, 1.3, 1.2, r"$\mathrm{CH_3COOH}$")
    words(c, 0.1, 0.4, "number in a circle: outer electrons of the rhodium", pos="right", colour="mutedtext")
