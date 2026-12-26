"""I2, Chapter 9, fig:hsb-three-drawings. Three drawings of a soft ion. P has no numbers on its axis."""

from _i2_09 import FOUR, STRUT, halides, page, row

from chb.figlib import FULL, figure

DRAWN = (("P", {"F": 6.0, "Cl": 1.5, "Br": 0.6, "I": 0.1}, False), ("Q", {"F": 0.4, "Cl": 3.3, "Br": 4.6, "I": 6.6}, True), ("R", {"F": 1.85, "Cl": 1.55, "Br": 1.70, "I": 2.00}, True))


@figure("i2-09-problem-three-drawings", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Three graphs with fluoride, chloride, bromide and iodide. P falls steeply, and its axis has no numbers. Q rises from 0.4 to 6.6. R stays between 1.5 and 2.")
def three(c):
    page(c, FULL, 1.95)
    p, q, r = (d[1] for d in DRAWN)
    assert p["F"] > p["I"] and q["I"] > q["F"] and max(r.values()) - min(r.values()) < 0.5
    for k, (name, values, numbers) in enumerate(DRAWN):
        x = 0.75 + 4.5 * k
        at = halides(c, x, 0.65, 3.4, 3.2, 0, 7, step=2, title=False, numbers=numbers)
        row(c, at, None, values=values, r=0.1, width=1.5)
        c.text((x + 1.7, 4.55), STRUT + r"\textbf{" + name + "}", gap=0)
        c.label((x + 0.12, 4.1), r"\log K_1", pos="right", gap=0)
