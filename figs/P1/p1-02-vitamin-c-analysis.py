"""P1, Chapter 2, fig:mol-vitamin-c. From the percentages of an analysis to moles and to a ratio of atoms."""

from _p1_02 import ATOM, FACE, JUICE

from chb.figlib import FULL, figure

MOLES = {e: p / ATOM[e] for e, p in JUICE.items()}
RATIO = {e: 3 * n / min(MOLES.values()) for e, n in MOLES.items()}
assert [f"{RATIO[e]:.2f}" for e in "CHO"] == ["3.00", "3.93", "3.01"]


@figure("p1-02-vitamin-c-analysis", size=(FULL, 2.3), kind="graph",
        alt="Three groups of bars for carbon, hydrogen and oxygen. Mass in 100 g: 40.9, 4.5 and 54.6 g. Amount in 100 g: "
            "3.41, 4.46 and 3.41 mol. Divided by the smallest and times three: 3.00, 3.93 and 3.01.")
def analysis(c):
    for k, (title, values, digits) in enumerate((("grams in 100 g", JUICE, 1), ("moles in 100 g", MOLES, 2),
                                                 ("times 3 / smallest", RATIO, 2))):
        x0, top = 4.9 * k, max(values.values())
        c.segment((x0 - 0.15, 0), (x0 + 3.45, 0), color="muted", width=0.7)
        for i, (e, v) in enumerate(values.items()):
            x, h = x0 + 1.15 * i, 2.6 * v / top
            c.polygon([(x, 0), (x + 0.95, 0), (x + 0.95, h), (x, h)], fill=FACE[e], width=0.8)
            c.text((x + 0.475, h + 0.3), f"{v:.{digits}f}")
            c.text((x + 0.475, -0.35), e)
        c.text((x0 + 1.65, 3.55), title)
        if k:
            c.arrow((x0 - 1.1, 1.3), (x0 - 0.4, 1.3), width=1.2)
