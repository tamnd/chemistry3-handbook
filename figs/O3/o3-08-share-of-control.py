"""O3, Chapter 8, fig:kie-share. The effect that is seen against the share of control, for a true effect of 6.9."""

from _o3_08 import curve, dot, figure, graph, page
W, H = 4.5, 2.7


def seen(share):
    return 1 + share * 5.9


@figure("o3-08-share-of-control", size=(W, H), aspect="auto", kind="graph",
        alt="A straight line from an effect of 1 at a share of control of 0 to 6.9 at a share of 1. Points at 0.1, 0.24 and 0.5 have the effects "
            "1.6, 2.4 and 4.0.")
def share_of_control(c):
    page(c, W, H)
    f = graph(c, (1.0, 1.1, 10.9, 6.0), (0, 1), (0, 8), "share of control $C$ of the step with C−H", "the effect that you see", [0, 0.25, 0.5, 0.75, 1],
              [0, 2, 4, 6, 8], xl=["$0$", "$0.25$", "$0.5$", "$0.75$", "$1$"])
    curve(c, f, seen, 0, 1)
    for s, pos in ((0, "above right"), (0.1, "below right"), (0.24, "below right"), (0.5, "below right"), (1, "above left")):
        dot(c, f, s, seen(s), f"${seen(s):.1f}$" if s else "$1$", pos, "accent")
