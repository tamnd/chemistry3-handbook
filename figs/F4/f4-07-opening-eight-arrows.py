"""F4, Chapter 7, fig:arr-opening. Eight lines of chemistry on one page, each with one kind of arrow and no words."""

from _f4_arrows import PT, arrow
from _f4_tags import page, tint

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

H = 3.35
TOP, STEP, LEFT, RIGHT = 7.55, 2.1, 0.4, 6.75


def number(c, n, x, y):
    c.circle((x, y), 0.21, color=None, fill=tint("ink", 0.86))
    c.label((x, y), str(n), pos="center")


@figure("f4-07-opening-eight-arrows", size=(FULL, H), aspect="auto", kind="structure",
        alt="Eight numbered lines, each with an arrow and no words. 1: hydrogen and oxygen, a plain arrow, water. 2: acetic acid "
            "and water, two half arrows that point against each other, acetate and H3O+. 3: two drawings of the acetate ion with a "
            "two-headed arrow between them. 4: hydroxide and acetic acid with two curved arrows. 5: a chlorine molecule with two "
            "curved arrows that have half a head. 6: ethyl acetate, an open double arrow, acetic acid and ethanol. 7: hydrogen "
            "chloride with a straight arrow over it from Cl to H. 8: a platinum atom with an arrow from each of two ammonia molecules and a line to each of two chlorine atoms.")
def opening_eight_arrows(c):
    page(c, FULL, H)
    c.fixed = 1.0
    c.rounded_rect(0.02, 0.02, 2.54 * FULL - 0.02, 2.54 * H - 0.02, 0.12, color="muted", width=0.6)
    ys = [TOP - STEP * i for i in range(4)]
    for i, y in enumerate(ys):
        number(c, 2 * i + 1, LEFT, y)
        number(c, 2 * i + 2, RIGHT, y)
    x, r = LEFT + 0.55, RIGHT + 0.45
    ch.conserved({"H2": 2, "O2": 1}, {"H2O": 2})
    c.label((x, ys[0]), r"2\,\mathrm{H_2} + \mathrm{O_2}", pos="right", gap=0)
    arrow(c, "one-way", (x + 1.75, ys[0]), 1.0)
    c.label((x + 2.95, ys[0]), r"2\,\mathrm{H_2O}", pos="right", gap=0)

    acid, base = r"\mathrm{CH_3COOH}", r"\mathrm{CH_3COO^-}"
    c.label((r, ys[0]), acid + r" + \mathrm{H_2O}", pos="right", gap=0)
    arrow(c, "both-ways", (r + 2.55, ys[0]), 0.75)
    c.label((r + 3.42, ys[0]), base + r" + \mathrm{H_3O^+}", pos="right", gap=0)

    two = molecules.mechanism("mechanisms/ethanoate-two-drawings.yaml")
    molecules._place(c, x, ys[1], lambda cc, p: molecules.state(cc, two, 1, p, bond=0.72, arrows=False, letters=(1,)))
    arrow(c, "resonance", (x + 2.2, ys[1]), 0.9)
    molecules._place(c, x + 3.35, ys[1], lambda cc, p: molecules.state(cc, two, 2, p, bond=0.72, arrows=False, letters=(1,)))

    step = molecules.mechanism("mechanisms/ethanoic-acid-hydroxide.yaml")
    molecules._place(c, r, ys[1], lambda cc, p: molecules.state(cc, step, 1, p, bond=0.86, letters=(1,)))

    light = molecules.mechanism("mechanisms/chlorine-in-light.yaml")
    molecules._place(c, x + 0.6, ys[2], lambda cc, p: molecules.state(cc, light, 1, p, bond=1.2))

    c.label((r, ys[2]), r"\mathrm{CH_3COOC_2H_5}", pos="right", gap=0)
    arrow(c, "backward", (r + 2.05, ys[2]), 0.8)
    c.label((r + 2.98, ys[2]), acid + r" + \mathrm{C_2H_5OH}", pos="right", gap=0)

    h, cl, y = x + 0.75, x + 2.15, ys[3] - 0.1
    molecules._letters(c, (h, y), "H")
    molecules._letters(c, (cl, y), "Cl")
    c.segment((h + 0.2, y), (cl - 0.26, y), width=0.8)
    c.path([(cl + 0.05, y + 0.42), (h - 0.05, y + 0.42)], width=0.9, arrow="->")

    n, pt, y = r + 1.0, r + 2.65, ys[3]
    molecules._letters(c, (n, y), "N", 3, "left")
    molecules._letters(c, (pt, y), "Pt", color="ink")
    arrow(c, "metal", (n + 0.2, y), pt - n - 0.45)
    molecules._letters(c, (pt, y + 0.98), "N", 3, "right")
    c.path([(pt, y + 0.74), (pt, y + 5.6 * PT)], width=0.8, arrow="->")
    molecules._letters(c, (pt + 1.2, y), "Cl")
    c.segment((pt + 0.27, y), (pt + 0.95, y), width=0.8)
    molecules._letters(c, (pt, y - 0.95), "Cl")
    c.segment((pt, y - 5.6 * PT), (pt, y - 0.73), width=0.8)
