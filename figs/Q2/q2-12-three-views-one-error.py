"""Q2, Chapter 12, fig:err-three-views. An error as a thing to see, as a step in energy and as a point beside a line."""
from _q2_12 import ALL, BAD, FORCE, FULL, HYBRID, INK, MEASURED, STRUT, computed, figure, frame, lines, measured, middle, num, one, page, pl, structure, tint


@figure("q2-12-three-views-one-error", size=(FULL, 3.0), kind="three-views",
        alt="Three panels. Left, a glass of water with gas above it. Middle, an ethanol molecule above a water surface and an arrow down into the water, with a measured step of minus 20.9 and a computed step of minus 14.2 kJ/mol. Right, computed against measured energies: most points near the line of equal values, and ethanol 6.7 above it.")
def chart(c):
    page(c, FULL, 3.0)
    for x, words in ((2.0, "you see"), (6.7, "molecules"), (11.2, "a graph")):
        lines(c, x, 7.2, words, color="muted")
    # the glass
    c.polygon([(0.75, 1.2), (3.25, 1.2), (3.25, 3.6), (0.75, 3.6)], color=None, fill=tint("#3B82F6", 0.75))
    c.path([(0.75, 6.0), (0.75, 1.2), (3.25, 1.2), (3.25, 6.0)], color="ink", width=1.4)
    c.segment((0.75, 3.6), (3.25, 3.6), color="#3B82F6", width=1.4)
    lines(c, 2.0, 4.9, "gas")
    lines(c, 2.0, 2.4, "water")
    # the step
    c.polygon([(4.4, 1.2), (9.0, 1.2), (9.0, 3.3), (4.4, 3.3)], color=None, fill=tint("#3B82F6", 0.8))
    c.segment((4.4, 3.3), (9.0, 3.3), color="#3B82F6", width=1.4)
    middle(c, structure("structures/ethanol.yaml"), 20, 15, 0.6, (5.9, 5.3))
    d = one("ethanol")
    assert abs(d["measured"] + 20.9) < 0.05 and abs(d["computed"] + 14.2) < 0.05
    c.arrow((5.5, 4.2), (5.5, 1.45), color=MEASURED, width=1.8)
    c.arrow((7.3, 4.2), (7.3, 2.3), color=FORCE, width=1.8)
    lines(c, 5.65, 2.7, "measured", num(d["measured"], 1), pos="right", size="footnotesize")
    lines(c, 7.42, 2.7, "computed", num(d["computed"], 1), pos="right", color=FORCE, size="footnotesize")
    # the graph
    f = frame(c, (-26, 16), (-26, 16), (9.75, 1.2, 13.3, 6.4))
    f.axes("", "", xticks=(-20, 0), yticks=(-20, 0), over=0)
    c.path([f(-26, -26), f(16, 16)], color="muted", width=1.0)
    for r in ALL:
        if r["name"] != "ethanol":
            c.point(f(r["measured"], r["computed"]), color="light", r=1.5)
    c.segment(f(d["measured"], d["measured"]), f(d["measured"], d["computed"]), color=BAD, width=1.6)
    c.point(f(d["measured"], d["computed"]), color=FORCE, r=2.6)
    c.text(f(-24, -2), "ethanol", pos="right", gap=0)
    lines(c, 11.5, 0.35, "measured, kJ/mol", size="footnotesize")
    lines(c, 11.5, 6.75, "computed, kJ/mol", size="footnotesize")
    lines(c, 6.65, 0.75, "energy of the step, kJ/mol", size="footnotesize", color="muted")
