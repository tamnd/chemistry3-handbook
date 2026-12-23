"""S14, Chapter 8, fig:met-stack-three-layers. Two stacks of three packed layers, seen along the rows."""

from _s14_08 import COIN, COPPER, IRON, MARK, STRUT, Look, ball, layer, page

from chb.figlib import FULL, figure


@figure("s14-08-stack-three-layers", size=(FULL, 2.4), kind="crystal",
        alt="Two stacks of three layers of balls. In A a dashed line from a ball of the third layer goes straight down to a ball of the first layer. In B the same line ends in a "
            "hollow of the first layer.")
def stack_three_layers(c):
    page(c, FULL, 2.4)
    for k, kinds in enumerate(((0, 1, 0), (0, 1, 2))):
        look = Look(1.25 + 6.55 * k, 1.75, 1.12, 0.0, 16.0)
        balls = [(p, z) for z, kind in enumerate(kinds) for p in layer(kind, 5, 3, z)]
        for p, z in sorted(balls, key=lambda t: look.near(t[0])):
            ball(c, look(p), 0.5 * look.s, (COPPER, IRON, COIN)[z])
        top = max((p for p, z in balls if z == 2 and p[1] < 0.6), key=lambda p: -abs(p[0] - layer(kinds[2], 5, 1, 2)[2][0]))
        x, y = look(top)
        low = look((top[0], top[1], 0.0))[1]
        c.segment((x, y), (x, low), color=MARK, width=1.6, dash="dashed")
        c.point((x, y), color=MARK, r=2.2)
        c.point((x, low), color=MARK, r=2.2)
        c.text((look.x + 2.0 * look.s, 0.42), STRUT + ("A: ball above ball" if k == 0 else "B: ball above hollow"))
