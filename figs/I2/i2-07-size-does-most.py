"""I2, Chapter 7, fig:hmp-size. The heat against the radius for four ions whose stabilization is zero."""

from _i2_07 import GREY, HUE, RADIUS, frame, given, mark, page, say
from chb.figlib import FULL, figure


@figure("i2-07-size-does-most", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="The heat given out in water against the radius of the ion for the four ions without a stabilization: calcium 100 pm and 2469, manganese 83 pm and 2740, zinc 74 pm and 2937, magnesium 72 pm and 2815 kJ/mol. The first three rise "
            "as the ion shrinks. Magnesium lies 121 below zinc.")
def size_does_most(c):
    page(c, FULL, 2.65)
    g = frame(c, (104, 68), (2400, 3050), (1.7, 1.3, 9.3, 6.0))
    for y in (2500, 2600, 2700, 2800, 2900, 3000):
        c.segment(g(104, y), g(68, y), color="light", width=0.6)
    g.axes("", "", xticks=(), yticks=(2400, 2600, 2800, 3000), over=0.0, grid=False)
    for r in (100, 90, 80, 70):
        x = g(r, 2400)[0]
        c.segment((x, 1.3), (x, 1.2), width=0.9)
        say(c, x, 0.9, str(r))
    c.path([g(RADIUS[m], given(m)) for m in ("Ca", "Mn", "Zn")], color=GREY, width=1.1, dash="dashed")
    for metal, name, side, dx in (("Ca", "calcium", "right", 0.35), ("Mn", "manganese", "left", -0.3), ("Zn", "zinc", "left", -0.3), ("Mg", "magnesium", "center", 0)):
        x, y = g(RADIUS[metal], given(metal))
        mark(c, (x, y), metal, 0.13)
        say(c, x + dx, y + (0.1 if dx < 0 else -0.2 if dx else -0.42), name, pos=side)
    say(c, 5.5, 0.35, "radius of the ion in pm, smaller to the right", hue="muted")
    say(c, 0.1, 6.4, "heat given out, in kJ/mol", pos="right", hue="muted")
    say(c, 9.7, 4.9, "d electrons:", pos="right", hue="muted")
    for k, (m, words) in enumerate((("Ca", "calcium, magnesium: 0"), ("Mn", "manganese: 5"), ("Zn", "zinc: 10"))):
        say(c, 9.7, 4.25 - 0.62 * k, words, pos="right", hue=HUE[m])
    say(c, 9.7, 2.0, "all four: zero stabilization", pos="right", small=True)
