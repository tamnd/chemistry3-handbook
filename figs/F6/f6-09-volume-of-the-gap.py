"""F6, Chapter 9, fig:crd-volume-gap. The atomic volumes of the four neighbours and the two lines through the gap.

This is the still picture. The moving one is interactive/forecast-slider."""

from _f6_09 import FULL, GREY, SOURCE, M, dot, figure, page, say, tint

DENSITY = {"Al": 2.6, "In": 7.4, "Zn": 7.1, "As": 5.65}
VOLUME = {s: (113.4 if s == "In" else M[s]) / d for s, d in DENSITY.items()}
COLUMN = (VOLUME["Al"] + VOLUME["In"]) / 2
ROW = VOLUME["Zn"] + (VOLUME["As"] - VOLUME["Zn"]) / 3
X = {"Al": 3.4, "Zn": 3.4, "gap": 6.6, "In": 9.8, "next": 9.8, "As": 13.0}
Y = lambda v: 1.15 + 0.72 * (v - 8.5)


@figure("f6-09-volume-of-the-gap", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Atomic volumes over four places. A blue line goes from aluminium, 10.5, to indium, 15.3, and passes the gap at 12.9. A black line goes from zinc, 9.2, over the gap at 10.5 and a second empty place to arsenic, 13.3. "
            "The distance between the lines at the gap is the band.")
def volumes(c):
    page(c, FULL, 2.75)
    c.segment((1.6, 0.85), (1.6, 6.75), color=GREY, width=1.1)
    c.segment((1.6, 0.85), (13.3, 0.85), color=GREY, width=1.1)
    for v in range(9, 17):
        c.segment((1.52, Y(v)), (1.6, Y(v)), color=GREY, width=1.0)
        if v % 2 == 0:
            say(c, 1.45, Y(v), str(v), pos="left", color=GREY)
    say(c, 1.75, 6.65, r"volume in cm$^3$", pos="right", color=GREY)
    g = X["gap"]
    c.polygon([(g - 0.22, Y(ROW)), (g + 0.22, Y(ROW)), (g + 0.22, Y(COLUMN)), (g - 0.22, Y(COLUMN))], color=None, fill=tint(SOURCE, 0.75))
    c.segment((g, 0.85), (g, Y(COLUMN)), color=GREY, width=0.8, dash="dashed")
    c.segment((X["Al"], Y(VOLUME["Al"])), (X["In"], Y(VOLUME["In"])), color=SOURCE, width=1.8)
    c.segment((X["Zn"], Y(VOLUME["Zn"])), (X["As"], Y(VOLUME["As"])), color="ink", width=1.8)
    for s, side, up in (("Al", "left", 0.15), ("In", "right", 0.1), ("Zn", "left", 0), ("As", "left", 0.32)):
        dot(c, X[s], Y(VOLUME[s]), "computed", r=0.09)
        say(c, X[s] + (0.05 if s == "As" else -0.2 if side == "left" else 0.2), Y(VOLUME[s]) + up, f"{s} {VOLUME[s]:.1f}", pos=side, color=SOURCE if s in ("Al", "In") else "ink")
    for v, words, colour, up in ((COLUMN, "column", SOURCE, 0.32), (ROW, "row", "ink", -0.32)):
        c.circle((g, Y(v)), 0.1, color=colour, fill="white", width=1.4)
        say(c, g - 0.3 if v == COLUMN else g + 0.3, Y(v) + up, f"{words} {v:.1f}", pos="left" if v == COLUMN else "right", color=colour)
    say(c, g + 0.4, Y((ROW + COLUMN) / 2), "the band", pos="right", color=GREY)
    say(c, g, 0.5, "the gap")
    say(c, X["next"], 0.5, "the next gap, or In", color=GREY)
    say(c, X["Al"], 0.5, "one step before", color=GREY)
