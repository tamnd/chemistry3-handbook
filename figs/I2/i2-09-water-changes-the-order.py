"""I2, Chapter 9, fig:hsb-solvent. Zinc(II) with iodide in eight liquids, from table 1 of Persson 2018."""

from _i2_09 import FREED, HARD, STRUT, number, page

from chb.figlib import FULL, figure

LIQUIDS = (("water", -1.52), ("DMSO", -0.70), ("ethylene glycol", 2.36), ("pyridine", 2.45), ("methanol", 2.81), ("DMA", 3.8), ("HMPA", 4.06), ("acetonitrile", 4.5))


@figure("i2-09-water-changes-the-order", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Eight marks on a scale of log K1 from minus 2 to 5: water minus 1.52, DMSO minus 0.70, ethylene glycol 2.36, pyridine 2.45, methanol 2.81, DMA 3.8, HMPA 4.06, "
            "acetonitrile 4.5.")
def solvent(c):
    page(c, FULL, 2.45)
    a, b = 3.4, 12.2
    at = lambda v: a + (b - a) * (v + 2) / 7
    assert [v for _, v in LIQUIDS] == sorted(v for _, v in LIQUIDS)
    c.segment((a, 0.85), (b, 0.85), width=0.9)
    c.segment((at(0), 0.85), (at(0), 5.9), color="muted", width=0.8, dash="dashed")
    for v in range(-2, 6):
        c.segment((at(v), 0.85), (at(v), 0.77), width=0.9)
        c.label((at(v), 0.52), str(v), pos="center", gap=0, size="footnotesize", tick=True)
    c.label((b + 0.2, 0.85), r"\log K_1", pos="right", gap=0)
    for k, (name, v) in enumerate(LIQUIDS):
        y = 5.65 - 0.62 * k
        hue = FREED if name == "water" else HARD
        c.segment((a, y), (at(v), y), color="light", width=1.0, layer=0)
        c.text((a - 0.15, y), STRUT + name, pos="left", gap=0, color=hue if name == "water" else "ink")
        c.circle((at(v), y), 0.11, n=40, fill=hue, color=hue)
        c.label((at(v) + 0.25 if v != -0.70 else at(0) + 0.15, y), number(v, 1 if name in ("DMA", "acetonitrile") else 2), pos="right", gap=0, color=hue)
