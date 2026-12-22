"""P2, Chapter 6, fig:fas-two-mechanisms-one-law. Two sets of steps give the same rate law, so the law cannot choose."""

from _p2_06 import MARK

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

for left, right in (({"NO": 2, "Cl2": 1}, {"NOCl": 2}), ({"NO": 1, "Cl2": 1}, {"NOCl2": 1}),
                    ({"NOCl2": 1, "NO": 1}, {"NOCl": 2})):
    ch.conserved(left, right)


def frame(c, x0, y0, x1, y1, colour="muted", k=0.92):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, fill=tint(colour, k), width=0.7,
           layer=BACK)


@figure("p2-06-two-mechanisms-one-law", size=(FULL, 2.8), kind="drawing",
        alt="Two boxes with steps side by side. Left, one step: 2 NO and Cl2 meet and give 2 NOCl. Right, two steps: "
            "NO and Cl2 give NOCl2 and back, fast; then NOCl2 and NO give 2 NOCl, slowly. An arrow from each box "
            "leads to the same law, k times the square of NO times Cl2. Under the right box stands the question "
            "whether NOCl2 is there.")
def two_mechanisms_one_law(c):
    frame(c, 0, 3.4, 6.6, 6.2)
    frame(c, 7.4, 3.4, 15.2, 6.2)
    c.text((3.3, 6.65), "one step", pos="center")
    c.text((11.3, 6.65), "two steps", pos="center")
    c.label((3.3, 5.1), ch.equation({"NO": 2, "Cl2": 1}, {"NOCl": 2}), pos="center")
    c.text((3.3, 4.2), "three must meet at once", pos="center", color="muted")
    c.label((7.7, 5.4), r"\mathrm{NO + Cl_2 \rightleftharpoons NOCl_2}", pos="right", gap=0)
    c.text((14.9, 5.4), "fast", pos="left", color="muted", gap=0)
    c.label((7.7, 4.2), ch.equation({"NOCl2": 1, "NO": 1}, {"NOCl": 2}), pos="right", gap=0)
    c.text((14.9, 4.2), "slow", pos="left", color="muted", gap=0)
    frame(c, 4.6, 0.5, 10.4, 1.7, MARK, 0.86)
    c.label((7.5, 1.1), r"r = k\,[\mathrm{NO}]^2\,[\mathrm{Cl_2}]", pos="center", color="ink")
    c.arrow((3.3, 3.2), (5.6, 1.9), color=MARK, width=1.2)
    c.arrow((10.9, 3.2), (9.4, 1.9), color=MARK, width=1.2)
    c.text((13.2, 1.1), r"is $\mathrm{NOCl_2}$ there?", pos="center")
