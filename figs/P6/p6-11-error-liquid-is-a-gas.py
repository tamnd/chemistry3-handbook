"""P6, Chapter 11, fig:rdf-error. Points at random and balls that cannot overlap, each with its curve (simulated)."""

from _p6_11 import BEADS, FACTOR, FILL, FULL, GREY, TRAYS, WAY, graph, page, random, rect, through, tint, words

from chb.figlib import figure


@figure("p6-11-error-liquid-is-a-gas", size=(FULL, 3.3), kind="drawing",
        alt="Two square boxes with 85 circles each. On the left the circles lie anywhere and many overlap. On the right they "
            "lie close together but none overlaps. Under the left box a flat line at one. Under the right box a curve that is "
            "zero, then has a high peak, a valley and a second hill.")
def fig(c):
    page(c, FULL, 3.3)
    q = [(x, y) for x, y in TRAYS["beads-66"] if x < 60 and y < 60]
    rnd = random.Random(3)
    wrong = [(rnd.uniform(3, 57), rnd.uniform(3, 57)) for _ in q]
    print("balls", len(q))
    for x0, p, name in ((1.5, wrong, "wrong: anywhere"), (8.3, q, "the count: beside each other")):
        k = 3.9 / 60
        rect(c, x0, 3.9, x0 + 3.9, 7.8, color=GREY, width=1.0)
        for x, y in p:
            if 3 <= x <= 57 and 3 <= y <= 57:
                c.circle((x0 + k * x, 3.9 + k * y), 3 * k, color=WAY, width=0.7, fill=tint(WAY, 0.7) if p is q else None, layer=FILL)
        words(c, x0 + 1.95, 8.1, name)
        f = graph(c, (x0, 1.25, x0 + 3.9, 3.2), (0, 24), (0, 6), (0, 6, 12, 18, 24), (0, 1, 2, 4, 6), "distance / mm", "$g$")
        if p is q:
            through(c, f, BEADS["beads-66"], color=FACTOR)
            c.segment(f(0, 1), f(24, 1), color=GREY, width=0.9, dash="dashed")
        else:
            c.segment(f(0, 1), f(24, 1), color=FACTOR, width=1.8)
