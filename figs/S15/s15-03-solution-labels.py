"""S15, Chapter 3, fig:tbl-solution-labels. The four jars with all three numbers; the number that was given is in a frame."""

from _s15 import MARK, STRUT, page
from _s15_03 import N_A, TEN, WALL, jar

from chb.figlib import FULL, figure, tint

JARS = (("salt", "NaCl", "#9CA3AF", 0.62), ("water", "H_2O", "#0369A1", 0.5), ("copper", "Cu", "#B45309", 0.2), ("baking soda", "NaHCO_3", "#9CA3AF", 0.3))
ALL = {"salt": (("given", r"29.2\ \mathrm{g}"), ("", r"0.500\ \mathrm{mol}"), ("", r"3.01 \times 10^{23}")),
       "water": (("", r"36.0\ \mathrm{g}"), ("given", r"2.00\ \mathrm{mol}"), ("", r"1.20 \times 10^{24}")),
       "copper": (("", r"31.8\ \mathrm{g}"), ("", r"0.500\ \mathrm{mol}"), ("given", r"3.01 \times 10^{23}")),
       "baking soda": (("given", r"8.40\ \mathrm{g}"), ("", r"0.100\ \mathrm{mol}"), ("", r"6.02 \times 10^{22}"))}
assert f"{29.2 / TEN['salt'][0]:.3f}" == "0.500"
assert f"{2.00 * TEN['water'][0]:.1f}" == "36.0"
assert f"{2.00 * N_A:.2e}" == "1.20e+24"
assert f"{3.01e23 / N_A * WALL['Cu']:.1f}" == "31.8"
assert f"{8.40 / TEN['baking soda'][0]:.3f}" == "0.100"


@figure("s15-03-solution-labels", size=(FULL, 2.05), kind="drawing",
        alt="Four jars with full labels. Salt: 29.2 g, 0.500 mol, 3.01 times ten to the 23. Water: 36.0 g, 2.00 mol, 1.20 times ten to the 24. Copper: 31.8 g, 0.500 mol, 3.01 times ten to the 23. Baking soda: 8.40 g, 0.100 mol, 6.02 times ten to the 22. The number that was given has a frame.")
def f(c):
    page(c, FULL, 2.05)
    for x, (name, formula, colour, level) in zip((1.8, 5.1, 8.4, 11.7), JARS, strict=True):
        jar(c, x, 0.35, 2.75, 3.9, colour, level)
        c.rounded_rect(x - 1.25, 0.75, x + 1.25, 3.95, 0.06, width=0.8, fill="white")
        c.text((x, 3.62), STRUT + name)
        c.label((x, 3.15), rf"\mathrm{{{formula}}}", pos="center")
        c.segment((x - 1.1, 2.82), (x + 1.1, 2.82), color="muted", width=0.6)
        for k, (kind, words) in enumerate(ALL[name]):
            y = 2.4 - 0.58 * k
            if kind == "given":
                c.rounded_rect(x - 1.12, y - 0.26, x + 1.12, y + 0.26, 0.05, color=MARK, width=1.3, fill=tint(MARK, 0.9))
            c.label((x, y), words, pos="center")
