"""O3, Chapter 12: proton on the map."""

from _o3_12_draw import FULL, page, ACID, CENTRE, GREY, lines, model, pass_at, the_map, figure


@figure("o3-12-proton-on-the-map", size=(FULL, 3.35), aspect="auto", kind="graph",
        alt="A square map with lines of equal height. The road goes from the lower left corner to the upper right one over a "
            "pass in the middle. The pass of the stronger acid, an open point, lies lower on the map: the bond is less "
            "broken, and the proton is over as far as before.")
def proton_on_the_map(c):
    page(c, FULL, 3.35)
    at = the_map(c, 3.6, 1.5, 6.3, 0.0, 10)
    for q, text, pos in (((0, 0), ["acid and", "molecule"], "left"), ((1, 0), ["proton over,", "bond whole"], "right"), ((1, 1), ["proton over,", "bond broken"], "right"), ((0, 1), ["bond broken,", "no proton"], "left")):
        x, y = at(*q)
        c.circle((x, y), 0.1, fill=CENTRE if q in ((0, 0), (1, 1)) else GREY, color="ink", width=0.6, layer=5)
        lines(c, x + (0.5 if pos == "right" else -0.5), y + (0.2 if q[1] == 0 else -0.2), text, "ink" if q in ((0, 0), (1, 1)) else "mutedtext", pos=pos)
    a, b = at(*pass_at(0)), at(*pass_at(45))
    c.arrow(a, (b[0], b[1] + 0.1), color=ACID, width=1.6, layer=6)
    c.circle(a, 0.13, fill="ink", color="ink", width=0.8, layer=7)
    c.circle(b, 0.13, fill="white", color=ACID, width=1.6, layer=7)
    lines(c, 0.25, 4.7, ["the bond C\u2013O", "breaks: 0 to 1"], pos="right")
    lines(c, 10.3, 4.9, ["full: the first pass", "open: the pass with", "a stronger acid"], ACID, pos="right")
    model(c, 13.4, 0.25)
