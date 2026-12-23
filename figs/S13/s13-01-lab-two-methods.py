"""S13, Chapter 1, fig:ray-lab-two-methods. All 33 values of thomson1897 on one line, in nanograms for one coulomb."""

from collections import Counter

from _s13_01 import ELECTRON, FULL, HEAT, PLATES, RAY, RUBBER, figure
from chb.figlib import physics as ph

ROWS = [(f"tube {k}", 5 - int(k), [round(10 * x, 1) for t, _, x in HEAT if t == k], ELECTRON) for k in "123"]
ROWS.append(("plates", 1, [round(10 * x, 1) for *_, x in PLATES], RUBBER))
assert [round(sum(v) / len(v), 2) for _, _, v, _ in ROWS] == [4.15, 5.24, 8.67, 12.86] and sum(len(v) for _, _, v, _ in ROWS) == 33
assert round(sum(10 * x for *_, x in HEAT) / 26, 2) == 5.13 and round(sum(v := ROWS[0][2] + ROWS[1][2]) / len(v), 2) == 4.67
assert [round(sum(v) / len(v), 2) for g in ("Air", "Hydrogen", "Carbonic acid")
        for v in [[10 * x for t, q, x in HEAT if q == g and t != "3"]]] == [4.74, 4.74, 4.33]


@figure("s13-01-lab-two-methods", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A line from 0 to 16 nanograms for one coulomb with four rows of dots. Tube 1 of method one has twelve dots from 3.2 to 5.7, "
            "tube 2 has eleven from 4.6 to 6.3, tube 3 has three at 7, 9 and 10. The plates of method two have seven dots from 11 to 15. "
            "A dashed line at 5.69 marks the value of today, between the dots of tubes 1 and 2.")
def two(c):
    ph.plot_frame(c, 0, 16, 0.4, 4.9, x=r"\text{mass for one coulomb, ng}", y="", xticks=list(range(0, 17, 2)), yticks=[])
    c.segment((1000 * RAY, 0.4), (1000 * RAY, 4.9), color="muted", width=1.0, dash="dashed")
    c.text((1000 * RAY, 4.9), "today 5.69", pos="above", gap=2, color="mutedtext")
    for name, y, values, colour in ROWS:
        c.segment((0, y - 0.1), (16, y - 0.1), color="light", width=0.6)
        for x, n in Counter(values).items():
            for k in range(n):
                c.point((x, y + 0.24 * k), color=colour, r=2.4, hollow=colour == RUBBER)
        c.text((16, y), name, pos="right", gap=5)
