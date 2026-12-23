"""F3, Chapter 2, fig:usi-one-litre-of-syrup. The chain from one litre of syrup to its moles of sugar, factor by factor."""

from math import cos, pi, sin

from _f3_02 import COUNT, GOOD, POINT, SUGAR, tint

from chb.figlib import FULL, figure

DENSITY = 200 / 0.162                               # g/L, 200 g of syrup in 162 mL
SHARE = 100 / 200
MASS = DENSITY * SHARE
AMOUNT = MASS / SUGAR
assert f"{DENSITY:.0f} {MASS:.0f} {AMOUNT:.2f}" == "1235 617 1.80"


@figure("f3-02-one-litre-of-syrup", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Four boxes in a row with three arrows. A litre of syrup. The first arrow, the density of 1235 grams for each "
            "litre, leads to 1235 grams of solution. The second, half a gram of sugar in each gram, leads to 617 grams "
            "of sugar, the lower half of the box. The third, one mole for 342.3 grams, leads to 1.80 moles, drawn as one "
            "full disc and one that is filled to four fifths.")
def one_litre_of_syrup(c):
    c.view(0, 381.6, 10, 150.4)
    w, h, y = 50, 62, 50
    xs = [8, 114, 220, 326]

    def box(x, top, fill, colour, dash=None):
        c.polygon([(x, y), (x + w, y), (x + w, y + top), (x, y + top)], fill=fill, color=colour, width=0.9, dash=dash)

    # The litre: an open cup, full to its mark.
    box(xs[0], h, tint(GOOD, 0.75), "none")
    c.path([(xs[0], y + h + 8), (xs[0], y), (xs[0] + w, y), (xs[0] + w, y + h + 8)], width=1.1)
    box(xs[1], h, tint(GOOD, 0.75), GOOD)
    box(xs[2], h, None, "muted", dash="dashed")
    box(xs[2], h * SHARE, tint(POINT, 0.5), POINT)
    c.text((xs[2] + w / 2, y + 0.75 * h), "water", gap=0, color="muted")
    c.text((xs[2] + w / 2, y + 0.25 * h), "sugar", gap=0)
    r = 14
    for k, part in enumerate((1.0, AMOUNT - 1)):
        cx, cy = xs[3] + w / 2, y + 15 + 32 * k
        c.circle((cx, cy), r, color=COUNT, width=0.9)
        n = 40
        arc = [(cx + r * sin(2 * pi * part * j / n), cy + r * cos(2 * pi * part * j / n)) for j in range(n + 1)]
        c.polygon(arc if part == 1 else [(cx, cy), *arc], fill=tint(COUNT, 0.55), color=COUNT, width=0.9)
    for x, a, b in zip(xs, ("1 L", "1235 g", "617 g", "1.80 mol"), ("of solution", "of solution", "of sugar", "of sugar"), strict=True):
        c.text((x + w / 2, y - 12), a, gap=0)
        c.text((x + w / 2, y - 24), b, gap=0)
    for k, (name, top, low) in enumerate((("density", "1235 g", "1 L"), ("mass fraction", "0.500 g", "1 g"), ("molar mass", "1 mol", "342.3 g"))):
        a, b = xs[k] + w + 4, xs[k + 1] - 4
        m = (a + b) / 2
        c.arrow((a, y + 24), (b, y + 24), width=1.3)
        c.text((m, y + 52), top, gap=0)
        c.segment((m - 17, y + 45), (m + 17, y + 45), width=0.7)
        c.text((m, y + 37), low, gap=0)
        c.text((m, y + 86), name, gap=0, color=POINT)
        c.segment((m, y + 78), (m, y + 61), color=POINT, width=0.5)
