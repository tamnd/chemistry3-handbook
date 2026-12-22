"""P2, Chapter 8, fig:pro-misconception-count-h. Two acids with 0.010 mol/L: the protons now, and the base that they take in the end."""

from _p2_08 import ACID, BASE, PKA, ph, weak_h

from chb.figlib import FULL, figure, tint

NOW = {"HCl": 0.010, "H3PO4": weak_h(0.010, ka=10 ** -PKA["H3PO4"])}
assert round(ph(NOW["H3PO4"]), 2) == 2.25 and f"{NOW['H3PO4']:.4f}" == "0.0056"


@figure("p2-08-misconception-count-h", size=(FULL, 1.75), kind="graph",
        alt="Two pairs of bars for hydrochloric and phosphoric acid with 0.010 moles in a litre. Oxonium ions now: 10 and 5.6 millimoles in a "
            "litre, so hydrochloric acid has more. Hydroxide taken in the end: 10 and 30, so phosphoric acid takes three times as much.")
def misconception_count_h(c):
    unit = 0.21
    for x0, head, values, colour in ((3.0, "oxonium now, mmol/L", (10, 1000 * NOW["H3PO4"]), ACID), (13.2, "hydroxide in the end, mmol/L", (10, 30), BASE)):
        c.text((x0, 5.9), head, pos="right", gap=0)
        for y, v in zip((3.2, 0.9), values, strict=True):
            c.polygon([(x0, y), (x0 + unit * v, y), (x0 + unit * v, y + 1.5), (x0, y + 1.5)], fill=tint(colour, 0.75), color=colour, width=1.0)
            c.label((x0 + unit * v, y + 0.75), f"{v:.1f}" if v % 1 else f"{v:.0f}", pos="right", gap=5)
        c.segment((x0, 0.5), (x0, 5.1), width=0.9)
    c.label((2.7, 3.95), r"\mathrm{HCl}", pos="left", gap=0)
    c.label((2.7, 1.65), r"\mathrm{H_3PO_4}", pos="left", gap=0)
