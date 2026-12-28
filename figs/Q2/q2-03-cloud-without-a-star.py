"""Q2, Chapter 3, fig:bas-without-star. The density of water in its plane without and with functions for leaning. Data: data/Q2/set-trials, clouds.csv."""
from _q2_03 import FULL, HF, STRUT, WAVE, boxes, figure, page, skeleton, table

DENSITY = (0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64)
CHANGE = (0.001, 0.002, 0.004, 0.008, 0.016)


@figure("q2-03-cloud-without-a-star", size=(FULL, 2.35), kind="drawing",
        alt="Three maps of a water molecule in boxes. The first two are grey clouds that look nearly the same. The third is their difference: red patches between the oxygen and the two hydrogens, and blue patches around them.")
def star(c):
    page(c, FULL, 2.35)
    data = [{k: float(v) for k, v in r.items()} for r in table("set-trials", "clouds")]
    k = 1.4
    for x, words, value, steps, plus in ((2.25, "6-31G", lambda r: r["plain"], DENSITY, HF), (6.73, "6-31G**", lambda r: r["starred"], DENSITY, HF), (11.2, "the difference", lambda r: r["starred"] - r["plain"], CHANGE, WAVE)):
        at = (x, 2.1)
        boxes(c, at, k, {(r["x_angstrom"], r["z_angstrom"]): value(r) for r in data}, steps, plus=plus)
        skeleton(c, at, k)
        c.text((x, 5.5), STRUT + words)
    c.text((4.5, 0.2), STRUT + "density", color="muted")
    c.text((11.2, 0.2), STRUT + "red: more with the stars", color="muted")
