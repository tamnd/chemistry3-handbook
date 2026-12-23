"""S13, Chapter 11, fig:fam-order-of-metals. Seven metals in the order in which they give electrons away, with the test for each step."""

from _s13 import page
from _s13_11 import GAS, SOFT, tint

from chb.figlib import FULL, figure

STEPS = (("K", "potassium", "catches fire on water"), ("Na", "sodium", "fizzes and runs on water"), ("Mg", "magnesium", "gas from weak acid; tarnishes in air"), ("Zn", "zinc", "gas from weak acid; covers iron against rust"),
         ("Fe", "iron", "gas from weak acid; rusts in damp air"), ("Cu", "copper", "no gas from weak acid"), ("Au", "gold", "no gas; never tarnishes in air"))


@figure("s13-11-order-of-metals", size=(FULL, 3.0), kind="drawing",
        alt="A stair with seven steps that goes down to the right. From the top: potassium burns on cold water, sodium fizzes and runs on it, magnesium is gas from weak acid; tarnishes in air, zinc steady, iron slow, and copper "
            "and gold give no gas. A dashed line stands between iron and copper, with the word hydrogen.")
def stair(c):
    page(c, FULL, 3.0)
    for k, (s, name, test) in enumerate(STEPS):
        y = 6.35 - 0.86 * k - (0.45 if k > 4 else 0)
        x = 0.4 + 0.62 * k
        c.rounded_rect(x, y, x + 1.15, y + 0.72, 0.06, color=SOFT, width=0.9, fill=tint(SOFT, 0.85 if k > 4 else 0.45 + 0.08 * k))
        c.label((x + 0.575, y + 0.36), rf"\mathrm{{{s}}}", pos="center")
        c.text((x + 1.35, y + 0.36), name, pos="right", gap=0)
        c.text((x + 3.45, y + 0.36), test, pos="right", gap=0, size="footnotesize", color="mutedtext")
    y = 6.35 - 0.86 * 4 - 0.225
    c.segment((0.4, y), (12.6, y), color=GAS, width=1.2, dash="dashed")
    c.text((0.4, y - 0.3), "hydrogen", pos="right", gap=0, size="footnotesize", color=GAS)
