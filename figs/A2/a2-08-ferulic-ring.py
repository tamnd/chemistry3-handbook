"""A2, Chapter 8, fig:cpl-ferulic. The three measured combs of the ring of ferulic acid and their places on the ring."""

from _a2_08 import AXIS, BIG, FULL, GREY, PROTON, SMALL, STRUT, figure, measured, molecules, page, ring, sheet, tag

WIDTH = 46
PARTS = ((0.3, 7.315, 7.245, (7.30, 7.28, 7.26), "2", (("2 Hz", SMALL),)), (4.35, 7.117, 7.047, (7.10, 7.08, 7.06), "6", (("8 Hz", BIG), ("2 Hz", SMALL))),
         (8.4, 6.823, 6.753, (6.80, 6.78, 6.76), "5", (("8 Hz", BIG),)))


@figure("a2-08-ferulic-ring", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Above, a ring with a side chain on 1, a group OCH3 on 3 and OH on 4, and hydrogens on 2, 5 and 6. Below, three measured signals with the same scale: H2 near 7.28 ppm with "
            "two lines 2 Hz apart, H6 near 7.08 ppm with four lines, and H5 near 6.79 ppm with two lines 8 Hz apart.")
def ferulic(c):
    page(c, FULL, 3.5)
    mol = molecules.structure("structures/benzene.yaml")
    q = ring(c, mol, 6.0, 6.95, 0.72, {1: ("", "ink"), 2: ("2", PROTON), 3: ("", "ink"), 4: ("OH", "ink"), 5: ("5", PROTON), 6: ("6", PROTON)}, stub=0.36)
    c.text((q[1][0] + 0.1, q[1][1] - 0.05), STRUT + "side chain", pos="right", gap=0, color=GREY)
    c.text((q[3][0] - 0.12, q[3][1]), STRUT + "OCH₃", pos="right", gap=0)
    c.text((9.1, 7.35), STRUT + "2 and 6: one place between", pos="right", gap=0, color=SMALL, size="small")
    c.text((9.1, 6.9), STRUT + "5 and 6: next door", pos="right", gap=0, color=BIG, size="small")
    for x0, left, right, ticks, name, steps in PARTS:
        s = sheet(c, (x0, x0 + WIDTH * (left - right), 1.1, 4.4), left, right, ticks, axis="")
        measured(c, s, 587)
        tag(c, x0 + 0.35, 4.0, name, r=0.27)
        for k, (words, ink) in enumerate(steps):
            c.text((x0 + 3.95, 3.9 - 0.45 * k), STRUT + words, color=ink, pos="left", gap=0)
    c.text((6.0, 0.25), STRUT + AXIS)
