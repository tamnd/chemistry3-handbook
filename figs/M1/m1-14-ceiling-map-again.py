"""M1, Chapter 14: the ceilings of seven pure monomers on one line."""

from _m1_14 import CEILING, FILL, RIGHT, WRONG, dot, page, tint, words

from chb.figlib import FULL, figure

H = 1.75


@figure("m1-14-ceiling-map-again", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line of temperature from 0 to 700 degrees Celsius with seven points: alpha-methylstyrene 66, isobutene 175, methyl "
             "methacrylate 198, styrene 395, isoprene 466, butadiene 585, ethene 610. On the left stands: the zip opens easily. On the "
             "right: other bonds break first.")
def ceilings(c):
    page(c, FULL, H)
    x0, x1 = 0.7, 12.8


    def at(t):
        return x0 + (x1 - x0) * t / 700


    for k in range(28):
        a, b = at(25 * k), at(25 * (k + 1))
        c.polygon([(a, 1.75), (b, 1.75), (b, 2.15), (a, 2.15)], fill=tint(RIGHT if k < 14 else WRONG, 0.45 + 0.5 * (1 - abs(k - 13.5) / 13.5)), color=None, layer=FILL)
    c.segment((x0, 1.75), (x1, 1.75), color="ink", width=0.9)
    for t in range(0, 701, 100):
        c.segment((at(t), 1.75), (at(t), 1.63), color="ink", width=0.9)
        words(c, at(t), 1.35, str(t))
    words(c, x1, 0.85, "ceiling of the pure monomer in °C", "ink", "left")
    places = ((2.75, 1.7), (3.35, 2.9), (2.75, 5.3), (3.35, 7.2), (2.75, 8.35), (2.75, 10.4), (3.35, 12.0))
    for (name, t), (y, x) in zip(CEILING.items(), places, strict=True):
        dot(c, (at(t), 1.95))
        c.segment((at(t), 2.07), (x, y - 0.22), color="muted", width=0.7)
        words(c, x, y, f"{name} {t}")
    words(c, x0, 4.1, "the zip opens easily", RIGHT, "right")
    words(c, x1, 4.1, "other bonds break first", WRONG, "left")
