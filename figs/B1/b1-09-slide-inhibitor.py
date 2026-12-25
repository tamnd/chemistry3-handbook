"""B1, Chapter 9, fig:inh-slide. The invented inhibitor "I" at two amounts on the same seat and on another seat, the still of interactive/slide-inhibitor."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import dot, line, plain, say
from _b1_09 import BRAKE, FREE, other, same
from chb.figlib import FULL, figure


@figure("b1-09-slide-inhibitor", size=(FULL, 2.9), kind="graph",
        alt="Two graphs of the rate against the substrate, up to 20 times K M. Left, brake on the same seat: the two curves with the brake at 1 and at 4 times K I climb towards the dashed curve without it. Right, brake on another seat: "
            "the two curves end at a half and at a fifth of the dashed one.")
def draw(c):
    page(c, FULL, 2.9)
    for k, (law, head) in enumerate(((same, "I on the same seat"), (other, "I on another seat"))):
        x = 1.05 + 6.55 * k
        at = graph(c, x, 1.35, 4.75, 4.5, (0, 20), (0, 1.05), (0, 5, 10, 15, 20), (0, 0.25, 0.5, 0.75, 1), r"substrate in units of $K_\mathrm{M}$", "", fx=plain, fy=plain)
        say(c, (x, 6.95), head, "right", "ink", gap=0)
        say(c, (x, 6.15), "share of the highest rate", "right", "mutedtext", gap=0)
        line(c, at, same, 0, 20, FREE, 1.5, "dashed", power=2)
        for i, wide in ((1, 1.6), (4, 2.6)):
            line(c, at, lambda s, q=i, f=law: f(s, q), 0, 20, BRAKE, wide, power=2)
            half = (1 + i, 0.5) if k == 0 else (1, 0.5 / (1 + i))
            assert abs(law(half[0], i) - half[1]) < 1e-12
            dot(c, at(*half), "ink", 0.09)
            px, py = at(20, law(20, i))
            say(c, (px, py), ("1", "4")[i == 4] + r" $K_\mathrm{I}$", "right", BRAKE)
        px, py = at(20, same(20))
        say(c, (px, py + 0.15), "no I", "right", FREE)
