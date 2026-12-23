"""P3, Chapter 14, fig:cou-four-laws. The line of zinc oxide, and the law behind each part of it."""

from _p3_14 import COLOUR, FULL, GIBBS, GREY, figure, gibbs, page, pl, tint, words

H = 3.5
SLOPE = (gibbs("ZnO", 600) - gibbs("ZnO", 298.15)) / (600 - 298.15)
START = gibbs("ZnO", 298.15) - 298.15 * SLOPE
assert abs(START + 701) < 2, START


@figure("p3-14-four-laws", size=(FULL, H), kind="graph",
        alt="The line of zinc oxide rises from minus 641 kilojoules at 298 K to minus 495 at 1000 K. A dashed piece leads back to 0 K at minus 701. Four notes point at the graph: zeroth law, there is a temperature, at the axis; first law, heats add, "
            "at the left end; second law, the slope is minus the entropy change and the lower line wins, at the middle; third law, the number for the slope, at a small triangle under the line.")
def laws(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1100), (-750, -450), box=(1.5, 1.0, 9.0, 8.3))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(0, 1001, 200), yticks=range(-750, -449, 50), over=0.25)
    colour = COLOUR["ZnO"]
    c.path([tuple(f(0, START)), tuple(f(298.15, gibbs("ZnO", 298.15)))], color=colour, width=1.4, dash="dashed")
    ts = (298.15, 400, 500, 600, 700, 800, 900, 1000)
    c.path([tuple(f(t, gibbs("ZnO", t))) for t in ts], color=colour, width=2.4)
    a, b = 450, 850
    ga, gb = gibbs("ZnO", a), gibbs("ZnO", b)
    c.path([tuple(f(a, ga)), tuple(f(b, ga)), tuple(f(b, gb))], color=GREY, width=1.0)
    c.points([f(0, START)], r=3.2, color=colour)
    notes = ((8.0, "second law", ["the slope is $-\\Delta S^\\circ$, and", "the lower line wins"], f(760, gibbs("ZnO", 760))),
             (6.2, "third law", ["the number for the slope,", "from heat capacities"], f(b, (ga + gb) / 2)),
             (4.4, "first law", ["heats add: near the left", "end stands $\\Delta H^\\circ$"], f(0, START)),
             (2.6, "zeroth law", ["there is a temperature", "to put on an axis"], f(1020, -750)))
    for y, law, rows, p in notes:
        c.segment((9.3, y - 0.05), tuple(p), color=GIBBS, width=0.7, dash="dotted" if law == "first law" else "solid")
        c.rounded_rect(9.3, y - 0.85, 13.35, y + 0.75, 0.12, color=GIBBS, fill=tint(GIBBS, 0.93), width=0.8)
        words(c, (9.45, y + 0.4), law, pos="right", colour=GIBBS)
        words(c, (9.45, y - 0.27), rows, pos="right", size="footnotesize", gap=0.38)
