"""P1, Chapter 4, fig:nuc-evidence-table. The five experiments of the chapter: what was seen, and what had to go."""

import math

from _p1_04 import GOLD, METAL, NEG, POS, sign_disc

from chb.figlib import BACK, FULL, figure, tint

ROWS = (("Thomson, 1897", ("The ray turns away from a", "negative plate, and it is the", "same with each metal."),
         ("the atom without parts",)),
        ("Millikan, 1913", ("The charge of a drop goes", "up and down in equal steps."), ("charge that you can pour", "in any amount")),
        ("Rutherford, 1911", ("One alpha particle in 20,000", "turns by a right angle or so."), ("the atom that is filled", "with something")),
        ("Moseley, 1913", ("The X-ray lines go in equal", "steps from metal to metal."), ("the mass as the number", "that orders the elements")),
        ("Aston, 1919", ("Chlorine has lines at 35 and 37,", "and none at 35.46."), ("equal atoms", "in one element")))
H = 1.5


def icon(c, i, y):
    """A small sign for each experiment in the first column, with its centre at the height y."""
    if i == 0:
        c.rounded_rect(0.1, y + 0.42, 1.5, y + 0.52, 0.02, color="ink", width=0.4, fill=tint(METAL, 0.5))
        c.rounded_rect(0.1, y - 0.52, 1.5, y - 0.42, 0.02, color="ink", width=0.4, fill=tint(METAL, 0.5))
        c.curve([(0.1 + 0.07 * k, y + 0.15 - 0.4 * (k / 20) ** 2) for k in range(21)], color=NEG, width=1.3)
    elif i == 1:
        c.circle((0.8, y), 0.5, color=GOLD, width=0.7, fill=tint(GOLD, 0.75), layer=BACK)
        for p in ((0.62, y + 0.17), (1.0, y + 0.1), (0.76, y - 0.2)):
            sign_disc(c, p, -1, 0.13)
    elif i == 2:
        c.circle((1.2, y), 0.1, color=None, fill=POS)
        c.arrow((0.0, y + 0.42), (1.6, y + 0.42), color="ink", width=0.8)
        # a hyperbola around the centre: the far branch of a push, with its axis turned
        bend = []
        for k in range(-20, 21):
            u, v = 0.26 * math.cosh(k / 9), 0.07 * math.sinh(k / 9)
            ang = math.radians(180 + 10)
            bend.append((1.2 + u * math.cos(ang) - v * math.sin(ang), y - 0.05 + u * math.sin(ang) + v * math.cos(ang)))
        bend = [q for q in bend if q[0] > -0.02]
        c.curve(bend, color=POS, width=0.9)
        low = min(bend[0], bend[-1], key=lambda q: q[1])
        near = bend[1] if low == bend[0] else bend[-2]
        c.arrow(near, low, color=POS, width=0.9)
    elif i == 3:
        for k in range(4):
            c.segment((0.15 + 0.35 * k, y + 0.45 - 0.3 * k), (0.48 + 0.35 * k, y + 0.45 - 0.3 * k), color="ink", width=1.6)
    else:
        c.segment((0.1, y - 0.45), (1.5, y - 0.45), color="ink", width=0.6)
        c.segment((0.55, y - 0.45), (0.55, y + 0.5), color=NEG, width=2.0)
        c.segment((1.1, y - 0.45), (1.1, y - 0.14), color=NEG, width=2.0)


@figure("p1-04-evidence-table", size=(FULL, 3.55), kind="story",
        alt="A table with a small picture for each experiment. Thomson 1897: the ray turns away from the negative plate and is the same with each metal; the "
            "atom without parts had to go. Millikan 1913: the charge of a drop changes in equal steps; charge in any amount "
            "had to go. Rutherford 1911: one alpha particle in 20,000 turns by about a right angle; the filled atom had to "
            "go. Moseley 1913: X-ray lines go in equal steps; mass as the order of the elements had to go. Aston 1919: "
            "chlorine has lines at 35 and 37; equal atoms in one element had to go.")
def evidence_table(c):
    x1, x2, x3, end = 2.0, 5.0, 10.4, 14.6
    top = H * len(ROWS)
    c.view(-0.1, end + 0.1, -0.05, top + 0.85)
    for x, words in ((x1, "who"), (x2, "what was seen"), (x3, "what had to go")):
        c.text((x, top + 0.4), words, pos="right", gap=0, color="muted")
    for i, (who, seen, gone) in enumerate(ROWS):
        y = top - H * (i + 0.5)
        c.segment((0, y + H / 2), (end, y + H / 2), color="muted", width=0.4)
        icon(c, i, y)
        for x, lines, col in ((x1, (who,), "ink"), (x2, seen, "ink"), (x3, gone, POS)):
            for k, words in enumerate(lines):
                c.text((x, y + 0.4 * ((len(lines) - 1) / 2 - k)), words, pos="right", gap=0, color=col, size="footnotesize")
    c.segment((0, 0), (end, 0), color="muted", width=0.4)
