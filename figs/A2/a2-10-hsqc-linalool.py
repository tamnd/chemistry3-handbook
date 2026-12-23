"""A2, Chapter 10, fig:crs-hsqc-linalool. The measured HSQC map of linalool, record 1138 of the BMRB."""

from _a2_10 import CARBON, CARBONS, FULL, HSQC, PROTONS, Axis, carbon_side, figure, frame, lines, page, trace


@figure("a2-10-hsqc-linalool", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="The measured HSQC map of linalool. Across the proton shift in two pieces, from 6.1 to 4.9 and from 2.2 to 1.1, with the "
            "proton spectrum and the letters a to i on top. Down the carbon shift in three pieces with the letters A to J at the left. "
            "Nine spots: a at A, b and d at D, c at C, e at I, f at H, g at J, h at F, i at G. Dashed lines run at B and at E, and no "
            "spot stands on them.")
def hsqc(c):
    page(c, FULL, 3.55)
    across = Axis([(6.1, 4.9, 1.15, 6.0), (2.2, 1.1, 6.35, 12.55)])
    down = Axis([(14, 46, 7.35, 5.0), (69, 78, 4.8, 4.15), (107, 149, 3.95, 1.3)])
    frame(c, across, down, (6, 5.6, 5.2, 2.0, 1.8, 1.6, 1.4, 1.2), (20, 30, 40, 74, 110, 120, 130, 140))
    for n in "BE":
        for _, _, p, q in across.pieces:
            c.segment((p, down.at(CARBONS[n])), (q, down.at(CARBONS[n])), color=CARBON, width=1.0, dash="dashed")
    lines(c, "1138-hsqc", across, down, (20, 60, 200, 700), HSQC, 0.7)
    trace(c, across, 7.42, 0.95, (0.05, 0.22), PROTONS)
    carbon_side(c, down, 1.08, CARBONS)
