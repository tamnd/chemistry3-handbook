"""F3, Chapter 5, fig:bud-budget-syringe. The budget as bars, with the total below."""

from _f3_05 import BUDGET, MEAN, READ, SPREAD, TOTAL

from chb.figlib import WIDE, figure, tint

NAMES = {"marks": "marks of the syringe", "scale": "factor of the scale", "hand": "hand, five fills", "steps": "steps of the display",
         "temperature": "temperature"}


@figure("f3-05-budget-syringe", size=(WIDE, 2.3), kind="graph",
        alt="Horizontal bars. Marks of the syringe 2.31 percent, factor of the scale 1.15, hand 0.43, steps of the display 0.08, temperature "
            "0.04. Under a line stands the total, 2.62 percent.")
def budget_syringe(c):
    unit = 4.0
    bars = [(NAMES[k], u, MEAN if k == "marks" else READ) for k, u in BUDGET.items()] + [("together", TOTAL, SPREAD)]
    for i, (name, u, colour) in enumerate(bars):
        y = -1.0 * i - (0.35 if name == "together" else 0)
        c.polygon([(0, y - 0.3), (u * unit, y - 0.3), (u * unit, y + 0.3), (0, y + 0.3)], color=colour, width=0.8,
                  fill=SPREAD if name == "together" else tint(colour, 0.65))
        c.text((-0.25, y), name, pos="left", gap=0)
        c.text((u * unit + 0.2, y), f"{u:.2f}" + r"\%", pos="right", gap=0, color=colour)
    c.segment((-6.2, -4.68), (TOTAL * unit + 1.6, -4.68), color="muted", width=0.7)
