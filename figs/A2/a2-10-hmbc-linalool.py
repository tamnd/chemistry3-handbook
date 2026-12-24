"""A2, Chapter 10, fig:crs-hmbc-linalool. The measured HMBC map of linalool, record 1138 of the BMRB."""

from _a2_10 import CARBONS, FULL, HMBC, PROTONS, Axis, carbon_side, figure, frame, lines, page, tint, trace


@figure("a2-10-hmbc-linalool", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="The measured HMBC map of linalool, with the proton spectrum on top and the carbon letters at the left. A shaded band lies "
            "over the row of E at 73.5 ppm. In it stand spots under a, b, d, e, h and i. Under the signal i at 1.28 stand tall spots "
            "at A, E and F and a column of small ones over the whole height. Under c stand spots at H, J, I and F.")
def hmbc(c):
    page(c, FULL, 3.55)
    across = Axis([(6.1, 4.9, 1.15, 6.0), (2.2, 1.1, 6.35, 12.55)])
    down = Axis([(14, 46, 7.35, 5.0), (69, 78, 4.8, 4.15), (107, 149, 3.95, 1.3)])
    frame(c, across, down, (6, 5.6, 5.2, 2.0, 1.8, 1.6, 1.4, 1.2), (20, 30, 40, 74, 110, 120, 130, 140))
    y = down.at(CARBONS["E"])
    for _, _, p, q in across.pieces:
        c.polygon([(p, y - 0.17), (q, y - 0.17), (q, y + 0.17), (p, y + 0.17)], color=None, fill=tint(HMBC, 0.86))
    lines(c, "1138-hmbc", across, down, (25, 80, 300, 1200), HMBC, 0.6)
    trace(c, across, 7.42, 0.95, (0.05, 0.22), PROTONS)
    carbon_side(c, down, 1.08, CARBONS)
