"""P7, Chapter 14, fig:abs-summary-map. The way through the chapter."""

from _p7 import GREY, STRUT, page
from _p7_14 import EV, LEFT, tint

from chb.figlib import FULL, figure

assert [f"{v / EV:.2f}" for v in LEFT.values()] == ["4.28", "4.44"]


def idea(c, x, y, w, h, lines, sure=True):
    """A box with a solid frame (measured) or a broken one (agreed or assumed)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=GREY if sure else "#B45309", width=1.0, dash="solid" if sure else "dashed", fill=tint(GREY if sure else "#B45309", 0.92))
    for k, t in enumerate(lines):
        c.text((x, y + 0.42 * ((len(lines) - 1) / 2 - k)), STRUT + t)


@figure("p7-14-summary-map", size=(FULL, 3.55), kind="map",
        alt="A map from the top down. Two wires give only differences, and light takes an electron from one piece of metal: both measured. They lead to a zero that is agreed, an electron at rest outside. From there a round trip: "
            "split and tear off, measured, and then a proton into the water, either through a surface, measured, or one ion by a rule, assumed. The first gives 4.44 volts, the second 4.28 volts. At the bottom: no cell voltage depends on it.")
def way(c):
    page(c, FULL, 3.55)
    c.text((6.73, 8.6), STRUT + "Has one electrode a height of its own?")
    idea(c, 2.7, 7.3, 4.6, 1.15, ["a meter with two wires:", "only differences"])
    idea(c, 10.76, 7.3, 4.6, 1.15, ["light and one metal:", "the work function"])
    idea(c, 6.73, 5.55, 5.4, 1.15, ["the zero that we choose:", "an electron at rest outside"], sure=False)
    idea(c, 6.73, 3.55, 3.7, 1.15, ["split, tear off:", "+1517.0 kJ/mol"])
    idea(c, 2.3, 3.55, 4.1, 1.15, ["proton, with the skin:", "−1088.4 kJ/mol"])
    idea(c, 11.16, 3.55, 4.1, 1.15, ["proton, by a rule:", "−1104.5 kJ/mol"], sure=False)
    idea(c, 4.0, 1.55, 3.6, 0.8, ["4.44 ± 0.02 V"])
    idea(c, 9.46, 1.55, 3.6, 0.8, ["4.28 ± 0.08 V"], sure=False)
    for p, q in (((3.6, 6.68), (4.8, 6.17)), ((9.86, 6.68), (8.66, 6.17)), ((6.73, 4.93), (6.73, 4.17)), ((2.9, 2.93), (3.5, 2.0)), ((5.7, 2.93), (4.8, 2.0)),
                 ((7.76, 2.93), (8.66, 2.0)), ((10.56, 2.93), (9.96, 2.0))):
        c.arrow(p, q, width=0.9)
    c.text((6.73, 0.5), STRUT + "No voltage of a cell depends on it.")
