"""S13, Chapter 2, fig:foi-steps. A stair of tens, from 1 mm down to the nucleus of gold."""

from _s13 import page

from chb.figlib import FULL, figure, tint

STEP = "#0F6868"


@figure("s13-02-powers-of-ten-steps", size=(FULL, 2.55), kind="drawing",
        alt="A stair that goes down from left to right in eleven steps. Each step is ten times smaller. The first is 1 mm, the head of "
            "a pin. After seven steps stands the width of a gold atom, 2.6 times that step, and after four more the width of its nucleus, 1.4 times that step.")
def steps(c):
    page(c, FULL, 2.55)
    x0, y0, w, h = 0.35, 5.65, 1.02, 0.42
    c.path([p for k in range(12) for p in ((x0 + w * k, y0 - h * k), (x0 + w * (k + 1), y0 - h * k))], color=STEP, width=1.8)
    for k in range(12):
        c.text((x0 + w * (k + 0.5), y0 - h * k), "1" if k == 0 else f"10^{{-{k}}}", pos="below", gap=3, math=True)
    c.text((x0 + 0.1, y0 + 0.05), "head of a pin", pos="above right", gap=2)
    c.text((x0 + w * 7 + 0.1, y0 - 7 * h + 0.02), "gold atom: 2.6 of these", pos="above right", gap=2)
    c.text((x0 + w * 12, y0 - 10 * h + 0.02), "nucleus: 1.4", pos="above left", gap=2)
    c.text((0.5, 0.45), "all widths in mm; each step is ten times smaller", pos="right", gap=0, color="muted")
