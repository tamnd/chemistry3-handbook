"""I2, Chapter 2, fig:lig-cyanide. Cyanide has a pair at both ends, and it stands between two metals in one line. Distances of Prussian blue."""

from _i2_02 import HUE, atom, bond, metal, page, pair

from chb.figlib import FULL, figure

SCALE = 0.0128
STEPS = (192, 115, 204)


@figure("i2-02-cyanide-with-two-ends", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Above, the free cyanide ion with one lone pair on carbon, to the left, and one on nitrogen, to the right. Below, the same ion between two "
            "metals M in one straight line. In Prussian blue it is 192 pm from metal to carbon, 115 pm from carbon to nitrogen and 204 pm from "
            "nitrogen to metal, together about 510 pm.")
def cyanide_with_two_ends(c):
    page(c, FULL, 1.95)
    x0 = 6.73 - SCALE * sum(STEPS) / 2
    xs = [x0 + SCALE * sum(STEPS[:k]) for k in range(4)]
    assert abs(sum(STEPS) - 510) < 5
    c.text((0.15, 4.2), r"\strut free", pos="right", gap=0, color="mutedtext")
    c.text((0.15, 2.05), r"\strut between two", pos="right", gap=0, color="mutedtext")
    for y, held in ((4.2, False), (2.05, True)):
        p, q = (xs[1], y), (xs[2], y)
        bond(c, p, q, 0.28, 0.28, order=3, gap=0.05)
        if held:
            bond(c, (xs[0], y), p, 0.36, 0.28, colour=HUE["C"], width=2.0)
            bond(c, q, (xs[3], y), 0.28, 0.36, colour=HUE["N"], width=2.0)
            metal(c, (xs[0], y), "M", 0.36)
            metal(c, (xs[3], y), "M", 0.36)
        else:
            pair(c, p, 180, 0.42, element="C", size=1.9)
            pair(c, q, 0, 0.42, element="N", size=1.9)
            c.label((xs[2] + 0.85, y + 0.25), "-", pos="center", tick=True, gap=0)
        atom(c, p, "C", r=0.28)
        atom(c, q, "N", r=0.28)
    y = 1.1
    c.segment((xs[0], y), (xs[3], y), color="muted", width=0.9)
    for x in xs:
        c.segment((x, y - 0.1), (x, y + 0.1), color="muted", width=0.9)
    for k, s in enumerate(STEPS):
        c.text(((xs[k] + xs[k + 1]) / 2, y - 0.4), rf"\strut {s} pm", gap=0, size="footnotesize")
    c.text((xs[3] + 0.6, y), r"\strut about 510 pm", pos="right", gap=0)
    c.text((xs[3] + 0.6, y - 0.45), r"\strut in Prussian blue", pos="right", gap=0, size="footnotesize", color="mutedtext")
