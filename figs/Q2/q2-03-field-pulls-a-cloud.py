"""Q2, Chapter 3, fig:bas-field. The change of the cloud of water in a field, in a small and in a large set. Data: data/Q2/set-trials, clouds.csv."""
from _q2_03 import FULL, INK, STRUT, boxes, figure, lines, page, skeleton, table

STEPS = (0.0005, 0.001, 0.002, 0.004, 0.008, 0.016)


@figure("q2-03-field-pulls-a-cloud", size=(FULL, 2.75), kind="drawing",
        alt="Two maps of the change of the cloud of a water molecule in a field, with the hydrogens on top. In 6-31G there are few coloured boxes, and they lie close to the molecule. In aug-cc-pVTZ the coloured boxes reach far around it.")
def field(c):
    page(c, FULL, 2.75)
    data = [{k: float(v) for k, v in r.items()} for r in table("set-trials", "clouds")]
    k = 1.55
    for x, words, key in ((2.9, "6-31G, 13 functions", "moved_small"), (8.2, "aug-cc-pVTZ, 92 functions", "moved_large")):
        at = (x, 2.9)
        boxes(c, at, k, {(r["x_angstrom"], r["z_angstrom"]): r[key] for r in data}, STEPS, window=(-1.6, 1.6, -1.5, 1.8))
        skeleton(c, at, k)
        c.text((x, 6.45), STRUT + words)
    c.arrow((12.2, 4.8), (12.2, 1.8), color=INK, width=1.6)
    lines(c, 12.2, 5.75, "the field", "pulls the", "electrons")
