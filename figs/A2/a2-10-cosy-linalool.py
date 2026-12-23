"""A2, Chapter 10, fig:crs-cosy-linalool. The measured COSY map of linalool, only what stands on both sides of the diagonal."""

from _a2_10 import COSY, FULL, GREY, PROTONS, WRONG, Axis, figure, frame, lines, page, trace


@figure("a2-10-cosy-linalool", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="The measured COSY map of linalool with the proton spectrum on top and, turned, at the left. Both axes are in two pieces. "
            "Spots away from the diagonal: a with b and with d, c with e, e with h, and weak ones c with f and c with g. Three red "
            "lines walk from a to b and d, from c to e, and from e to h. Marks that no walk uses: i with f and with g, f with e, and a small one of e with b. At the upper right is a crowd of spots between 1.7 and 1.3 ppm.")
def cosy(c):
    page(c, FULL, 3.55)
    across = Axis([(6.05, 4.95, 1.9, 6.7), (2.2, 1.15, 6.95, 12.5)])
    down = Axis([(1.15, 2.2, 7.35, 4.3), (4.95, 6.05, 4.1, 1.3)])
    frame(c, across, down, (6, 5.6, 5.2, 2.0, 1.8, 1.6, 1.4, 1.2), (1.4, 1.8, 2.2, 5.0, 5.4, 5.8), "shift of the proton in ppm, across and down")
    for (a, b, p, q), (u, v, s, t) in zip(across.pieces, reversed(down.pieces), strict=True):
        c.segment((p, across_y(down, a)), (q, across_y(down, b)), color=GREY, width=0.5, dash="dashed")
    lines(c, "1138-cosy-twins", across, down, (300, 700, 2000, 6000), COSY, 0.6)
    at = PROTONS
    for way in ("ab", "ad", "ce", "eh"):
        p, q = at[way[0]], at[way[1]]
        c.path([(across.at(p), down.at(p)), (across.at(q), down.at(p)), (across.at(q), down.at(q))], color=WRONG, width=1.1)
    trace(c, across, 7.42, 0.95, (0.05, 0.22), PROTONS)
    trace(c, down, 1.83, 0.95, (0.22, 0.05), PROTONS, turned=True)


def across_y(down, v):
    return down.at(min(max(v, 1.15), 6.05))
