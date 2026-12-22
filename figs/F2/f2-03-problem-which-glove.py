"""F2, Chapter 3, fig:eha-problem-which-glove. Four gloves with their cards. The times are for the solvent of the second task."""

from _f2_03 import GLOVE, PALM, SKIN, STEEL, THUMB, limbs, open_hand, place

from chb.figlib import FULL, figure, tint

CARDS = [("A", "thin nitrile", "solvent: 4 min"), ("B", "thin latex", "solvent: no time"), ("C", "laminate, and over", "it a thick glove:", "over 480 min"), ("D", "thick cotton,", "for hot things")]
THICK = [((-0.27, 0.8), (-0.37, 1.45), 0.15, 0.14), ((-0.06, 0.85), (-0.08, 1.6), 0.15, 0.14), ((0.15, 0.85), (0.2, 1.5), 0.15, 0.14), ((0.33, 0.72), (0.47, 1.22), 0.13, 0.12)]


def thick(c, at, size, colour, k, cuff):
    limbs(c, [((0, -0.95), (0, 0.12), 0.27, 0.25)], at, size, 0, False, fill=tint(SKIN, 0.6), edge=SKIN)
    c.polygon(place([(-0.42, cuff), (0.42, cuff), (0.34, 0.15), (-0.34, 0.15)], at, size, 0), fill=tint(colour, k), color="ink", width=1.1)
    limbs(c, [((0, 0.12), (0, 0.62), 0.34, 0.45), ((-0.2, 0.25), (-0.58, 0.66), 0.2, 0.16), ((-0.58, 0.66), (-0.7, 0.95), 0.16, 0.13), *THICK], at, size, 0, False, fill=tint(colour, k), edge="ink")


@figure("f2-03-problem-which-glove", size=(FULL, 2.75), kind="drawing",
        alt="Four gloved hands, each with a card. A: thin nitrile, solvent 4 minutes. B: thin latex, solvent, no time given. C: laminate, and over it a thick glove, over 480 "
            "minutes; it is long and goes up the arm. D: thick cotton, for hot things.")
def which(c):
    c.view(0, 13.4, 0, 6.95)
    s = 1.7
    for i, (letter, *lines) in enumerate(CARDS):
        x = 1.65 + 3.37 * i
        at = (x, 3.75)
        if i == 0:
            open_hand(c, at, s)
        elif i == 1:
            limbs(c, [((0, -0.95), (0, 0.12), 0.27, 0.25)], at, s, 0, False, fill=tint(SKIN, 0.6), edge=SKIN)
            c.polygon(place([(-0.31, -0.5), (0.31, -0.5), (0.31, 0.15), (-0.31, 0.15)], at, s, 0), fill=tint("#D9B44A", 0.6), color="#9A7A1E", width=1.0)
            limbs(c, [*PALM, *THUMB, ((-0.27, 0.8), (-0.36, 1.5), 0.115, 0.1), ((-0.08, 0.85), (-0.1, 1.68), 0.12, 0.1), ((0.12, 0.85), (0.16, 1.57), 0.115, 0.1),
                      ((0.3, 0.72), (0.42, 1.27), 0.1, 0.085)], at, s, 0, False, fill=tint("#D9B44A", 0.6), edge="#9A7A1E")
        elif i == 2:
            thick(c, at, s, GLOVE, 0.1, -0.92)
        else:
            thick(c, at, s, STEEL, 0.5, -0.6)
            for u, v in ((-0.2, 0.3), (0.05, 0.3), (0.25, 0.3), (-0.2, 0.55), (0.05, 0.55), (0.25, 0.55), (-0.1, -0.1), (0.12, -0.1), (-0.1, -0.35), (0.12, -0.35)):
                c.circle(place([(u, v)], at, s)[0], 0.05, fill="ink", color=None)
        c.text((x - 1.4, 6.4), letter, gap=0)
        c.rounded_rect(x - 1.6, 0.1, x + 1.6, 1.95, 0.12, fill="white", color=STEEL, width=0.8)
        for k, line in enumerate(lines):
            c.text((x, 1.03 + 0.27 * (len(lines) - 1) - 0.54 * k), r"\strut " + line, gap=0)
