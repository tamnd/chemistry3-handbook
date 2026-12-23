"""E1, Chapter 10, fig:glu-instant-glue-starts. How a chain of instant glue starts, with the ways of the pairs of electrons."""

from _e1_10 import NITROGEN, OXYGEN, bond2, letter, page, polar, words

from chb.figlib import FULL, figure

WAY = "#B45309"


def pull(c, p, a, b, q):
    """A curved arrow from p to q, with the two points that bend it."""
    pts = []
    for k in range(25):
        t = k / 24
        pts.append(tuple((1 - t) ** 3 * p[i] + 3 * (1 - t) ** 2 * t * a[i] + 3 * (1 - t) * t * t * b[i] + t ** 3 * q[i] for i in (0, 1)))
    c.path(pts[:-1], color=WAY, width=1.3)
    c.arrow(pts[-3], pts[-1], color=WAY, width=1.3)


def monomer(c, x, y, double=True, charge=False):
    """One molecule: the carbon at (x, y) that takes the next partner, and the carbon right of it with its two groups. Gives both."""
    a, b = (x, y), (x + 1.25, y)
    c.segment((x + 0.42, y), (b[0] - 0.2, y), color="ink", width=1.4)
    if double:
        bond2(c, (x + 0.42, y), (b[0] - 0.2, y), off=0.09, short=0.0, width=1.4)
    for ang, tex, r, dx in ((60, r"\mathrm{CN}", 0.3, 0.12), (-60, r"\mathrm{CO_2R}", 0.42, 0.3)):
        q = polar(b, ang, 0.95)
        c.segment(polar(b, ang, 0.2), polar(b, ang, 0.72), color="ink", width=1.4)
        c.label((q[0] + dx, q[1]), tex, pos="center", tick=False)
        assert r
    c.label(a, r"\mathrm{CH_2}", pos="center", tick=False)
    c.label(b, r"\mathrm{C}", pos="center", tick=False)
    if charge:
        c.label((b[0] - 0.24, b[1] + 0.27), "-", pos="center", tick=False, color=NITROGEN)
        for d in (-0.07, 0.07):
            c.circle((b[0] + 0.27, b[1] + d - 0.03), 0.03, color=NITROGEN, fill=NITROGEN)
    return a, b


def water(c, x, y, charge=False):
    c.label((x, y), r"\mathrm{H_2O}", pos="center", tick=False)
    if charge:
        c.label((x + 0.37, y + 0.28), "+", pos="center", tick=False, color=OXYGEN)
    else:
        for d in (-0.07, 0.07):
            c.circle((x + 0.42, y + d), 0.03, color=NITROGEN, fill=NITROGEN)


@figure("e1-10-instant-glue-starts", size=(FULL, 2.75), kind="mechanism",
        alt="Two rows. Row 1: water with a free pair of electrons beside a molecule with a double bond between CH2 and a carbon that carries CN and CO2R. One curved arrow goes from the pair to the "
            "CH2, another one from the double bond to the carbon. Row 2: water, now with a plus, is bound to CH2, and the carbon has a pair and a minus. A curved arrow goes from this pair to the CH2 "
            "of the next molecule, and another one from the double bond of that molecule to its carbon.")
def start(c):
    page(c, FULL, 2.75)
    y = 5.35
    words(c, 0.1, y + 1.15, "1. Water takes hold of the first molecule.", pos="right", gap=0)
    y = 4.75
    water(c, 1.6, y)
    monomer(c, 4.0, y)
    pull(c, (2.1, y + 0.05), (2.5, y + 0.75), (3.3, y + 0.75), (3.75, y + 0.3))
    pull(c, (4.75, y - 0.12), (4.75, y - 0.65), (5.1, y - 0.65), (5.2, y - 0.28))
    words(c, 7.2, y, ["Two groups pull", "at the electrons."], pos="right")
    words(c, 0.1, 2.95, "2. Its end takes hold of the next one.", pos="right", gap=0)
    y = 1.4
    water(c, 1.1, y, charge=True)
    c.segment((1.58, y), (2.0, y), color="ink", width=1.4)
    monomer(c, 2.4, y, double=False, charge=True)
    monomer(c, 6.6, y)
    pull(c, (4.05, y + 0.02), (4.7, y + 0.6), (5.8, y + 0.6), (6.35, y + 0.3))
    pull(c, (7.35, y - 0.12), (7.35, y - 0.65), (7.7, y - 0.65), (7.8, y - 0.28))
    words(c, 9.9, y, ["and so on, with the", "minus at the end"], pos="right")
    assert letter
