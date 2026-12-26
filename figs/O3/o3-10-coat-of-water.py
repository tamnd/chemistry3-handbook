"""O3, Chapter 10, fig:may-coat. A chloride ion with its water molecules, and one with fewer hydrogen bonds in ethanol. Places by hand."""

from _o3_10 import GREY, IN, OUT, around, ball, box, charge, cluster, ethanol_to_minus, model, np, page, water_to_minus, words

from chb.figlib import FULL, figure

H = 3.0


@figure("o3-10-coat-of-water", size=(FULL, H), kind="molecule-3d",
        alt="Left: a chloride ion with six water molecules around it, each with one hydrogen atom turned to the ion. Right: a chloride ion with three molecules of ethanol, each "
            "with the hydrogen atom of its OH turned to the ion, and an open side.")
def coats(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.1, 6.6, "in water"), (6.86, 13.36, "in ethanol")):
        box(c, x0, 0.75, x1, 6.9)
        words(c, (x0 + x1) / 2, 7.25, t)
    s = 0.44
    six = around(6, 90)
    cluster(c, [ball("Cl-")] + [water_to_minus((0, 0, 0), u, 2.25, spin=20 + 180 * (k % 2)) for k, u in enumerate(six)], (3.35, 3.85), s,
            bonds=[(0.4 * np.array(u), 1.95 * np.array(u)) for u in six])
    charge(c, 3.6, 4.1, r=0.13)
    three = [around(12, 0)[k] for k in (3, 6, 9)]
    cluster(c, [ball("Cl-")] + [ethanol_to_minus((0, 0, 0), u, 2.25, spin=sp) for u, sp in zip(three, (0, 90, 180), strict=True)], (10.3, 3.85), s,
            bonds=[(0.4 * np.array(u), 1.95 * np.array(u)) for u in three])
    charge(c, 10.55, 4.1, r=0.13)
    c.arrow((12.7, 3.85), (10.95, 3.85), color=OUT, width=1.4)
    words(c, 12.0, 4.2, "a way in", OUT)
    words(c, 3.35, 0.35, "no way in before some water has left", IN)
    words(c, 10.1, 0.35, "less to take off", GREY)
    model(c, 0.3, 1.05, "a model built by hand", "right")
