"""I2, Chapter 8, fig:mlo-three-facts. Three facts against points of charge: the size, the order and the place of the electrons."""

from _i2_08 import DISC, GREY, INSIDE, OUTSIDE, WRONG, page, panel, tint
from chb.figlib import FULL, figure


@figure("i2-08-what-is-not-explained", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three panels. One, the size: a short grey bar of 3300 and a long bar of 8500 for nickel with six water. Two, the order: carbon monoxide without charge has a gap of 34,150 and fluoride with a "
            "charge has 16,050. Three, the place: an iridium with six chloride; small arrows of a magnet stand on the iridium and also on two of the chlorides.")
def what_is_not_explained(c):
    page(c, FULL, 2.4)
    for k, words in enumerate(("1. the size", "2. the order", "3. the place")):
        panel(c, 0.15 + 4.42 * k, 0.1, 4.4 + 4.42 * k, 5.95, words, bold=True)
    for x, v, hue, say in ((1.3, 3300, GREY, "charges"), (3.2, 8500, OUTSIDE, "measured")):
        c.polygon([(x - 0.5, 1.5), (x + 0.5, 1.5), (x + 0.5, 1.5 + v / 2900), (x - 0.5, 1.5 + v / 2900)], fill=tint(hue, 0.6), color=hue, width=1.0)
        c.text((x, 1.75 + v / 2900), str(v), gap=0)
        c.text((x, 1.15), r"\strut " + say, gap=0, color="muted")
    c.text((2.28, 0.5), r"\strut nickel(II), six water", gap=0, color="muted")
    for x, v, hue, words, q in ((5.75, 16050, OUTSIDE, r"$\mathrm{F^-}$", "charge $1-$"), (7.65, 34150, INSIDE, r"$\mathrm{CO}$", "no charge")):
        c.polygon([(x - 0.5, 1.5), (x + 0.5, 1.5), (x + 0.5, 1.5 + v / 11600), (x - 0.5, 1.5 + v / 11600)], fill=tint(hue, 0.6), color=hue, width=1.0)
        c.text((x, 1.75 + v / 11600), f"{v:,}", gap=0)
        c.text((x, 1.15), r"\strut " + words, gap=0)
        c.text((x, 0.5), r"\strut " + q, gap=0, color="muted")
    o = (11.1, 3.15)
    for k, (u, v) in enumerate(((0, 1), (0, -1), (-0.9, 0.38), (0.9, 0.38), (-0.9, -0.38), (0.9, -0.38))):
        p = (o[0] + 1.42 * u, o[1] + 1.42 * v)
        c.segment(o, p, color="muted", width=1.0)
        c.circle(p, 0.36, fill=tint("#15803D", 0.72), color="#15803D", width=1.0)
        c.label((p[0] + (0.1 if k < 2 else 0), p[1]), r"\mathrm{Cl}", pos="center", gap=0, size="footnotesize", tick=True)
        if k < 2:
            c.arrow((p[0] - 0.2, p[1] - 0.24), (p[0] - 0.2, p[1] + 0.24), color=WRONG, width=1.4)
    c.circle(o, 0.42, fill=DISC, width=1.1)
    c.label((o[0] + 0.1, o[1]), r"\mathrm{Ir}", pos="center", gap=0, size="footnotesize", tick=True)
    c.arrow((o[0] - 0.24, o[1] - 0.36), (o[0] - 0.24, o[1] + 0.36), color=WRONG, width=2.2)
    c.text((11.1, 0.5), r"\strut magnet on the chlorine", gap=0, color="muted")
