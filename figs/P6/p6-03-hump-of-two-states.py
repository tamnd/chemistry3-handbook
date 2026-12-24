"""P6, Chapter 3, fig:prt-hump. The heat capacity of two states against kT divided by the gap."""

from _p6_03 import FACTOR, FULL, GREY, SMALL, graph, page, two_states, words

from chb.figlib import figure


@figure("p6-03-hump-of-two-states", size=(FULL, 2.8), kind="graph",
        alt="The heat capacity in R against kT divided by the gap, from 0 to 3. It is zero up to 0.1, climbs fast, "
            "has its top of 0.439 at 0.417, and falls slowly to 0.03 at 3.")
def f(c):
    page(c, FULL, 2.8)
    heat = lambda t: two_states(1 / t)[2] if t > 0.02 else 0.0
    top = max((t / 10000 for t in range(3000, 6000)), key=heat)
    assert round(top, 3) == 0.417 and round(heat(top), 3) == 0.439
    f = graph(c, (1.5, 1.35, 12.6, 6.0), (0, 3), (0, 0.5), (0, 1, 2, 3), (0, 0.2, 0.4), "$kT$ / gap", "heat capacity / $R$")
    c.segment(f(0, 0.439), f(top, 0.439), color=GREY, width=0.8, dash="dashed")
    c.segment(f(top, 0), f(top, 0.439), color=GREY, width=0.8, dash="dashed")
    f.curve(heat, 0, 3, color=FACTOR, width=1.6, n=400)
    c.point(f(top, 0.439), None)
    words(c, *(f(top, 0.439) + (0.25, 0.2)), "top: 0.439 $R$ at 0.417", pos="right")
    words(c, *f(2.3, 0.10), "both states nearly equal", color=GREY, size=SMALL)
