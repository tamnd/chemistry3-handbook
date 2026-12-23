"""A1, Chapter 2, fig:sep-blank-walks. An empty vessel goes through all steps and collects iron: 0.9, 0.4, 0.2 and 0.1 micrograms."""

from _a1_02 import ANALYTE, STRUT, TITRANT, WATER, W, box, cup, dot, go, page

from chb.figlib import FULL, figure

H = 2.5
STEPS = (("oven", 0.2), ("acid", 0.9), ("filter", 0.4), ("instrument", 0.1))
SUM = [round(sum(v for _, v in STEPS[:i + 1]), 1) for i in range(4)]
assert SUM == [0.2, 1.1, 1.5, 1.6]


@figure("a1-02-blank-walks-along", size=(FULL, H), aspect="auto", kind="drawing",
        alt="An empty vessel goes from left to right through oven, acid, filter and instrument. At each step an arrow from above brings iron in: 0.2, 0.9, 0.4 and 0.1 micrograms. The vessel "
            "collects small dots; the sums below are 0.2, 1.1, 1.5 and 1.6 micrograms.")
def blank(c):
    page(c, FULL, H)
    s = W / 5
    cup(c, 0.5 * s, 1.6, w=1.8, h=1.6)
    c.text((0.5 * s, 0.95), STRUT + "empty", color="mutedtext")
    for i, (name, v) in enumerate(STEPS):
        x = (i + 1.5) * s
        box(c, x - 1.15, 5.45, x + 1.15, 6.2, fill="#F1F5F9", color="#64748B", width=1.0)
        c.text((x, 5.82), STRUT + name)
        go(c, (x, 5.35), (x, 3.5), color=TITRANT, width=0.8 + 1.6 * v)
        c.text((x + 0.15, 4.5), STRUT + f"+ {v} $\\mu$g", pos="right", color=TITRANT)
        cup(c, x, 1.6, w=1.8, h=1.6, level=0.05 if i == 0 else 0.75, colour=WATER)
        for k in range(round(10 * SUM[i])):
            dot(c, x - 0.6 + 0.3 * (k % 5), 1.75 + 0.27 * (k // 5), r=0.08)
        go(c, (x - s + 1.0, 2.3), (x - 1.0, 2.3), width=1.2)
        c.text((x, 0.95), STRUT + f"{SUM[i]} $\\mu$g", color=ANALYTE)
    c.text((W / 2, 0.3), STRUT + "one dot is 0.1 $\\mu$g of iron that nobody asked for", color="mutedtext")
