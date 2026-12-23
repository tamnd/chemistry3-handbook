"""P4, Chapter 13, fig:jum-push-and-watch. At rest, a push, and a new rest."""

from _p4_13 import FULL, GREY, HIDDEN, PUSH, USED, frame, lines, math, page, way

from chb.figlib import figure


@figure("p4-13-push-and-watch", size=(FULL, 2.55), kind="graph",
        alt="A line of an amount against time. It is level at the old rest. At a red arrow with the word push the dashed line of the rest jumps to a higher level. The amount cannot jump: "
            "it runs up to the new level as an exponential. The distance to the new level is marked x.")
def push(c):
    page(c, FULL, 2.55)
    f = frame(c, (-2, 6), (0, 1), (1.0, 0.75, 12.2, 5.6))
    f.axes("t", "\\mathrm{amount}", "", "", xticks=(), yticks=(), over=0.3)
    old, new = 0.2, 0.75
    y = lambda t: new - (new - old) * math.exp(-t)
    f.curve(lambda t: old, -2, 0, color=USED, width=2.4)
    f.curve(y, 0, 6, color=USED, width=2.4)
    c.path([tuple(f(-2, old)), tuple(f(0, old)), tuple(f(0, new)), tuple(f(6, new))], color=GREY, width=1.0, dash="dashed")
    way(c, tuple(f(0, 0.02)), tuple(f(0, 0.17)), color=PUSH, width=2.4)
    c.text(f(0.12, 0.07), "push", pos="right", gap=0, color=PUSH)
    c.path([tuple(f(1, y(1))), tuple(f(1, new))], color=HIDDEN, width=1.4, arrow="<->")
    c.label(f(1.1, (y(1) + new) / 2), "x", pos="right", gap=2, color=HIDDEN)
    c.text(f(-1, old), "old rest", pos="above", gap=5)
    c.text(f(5, new), "new rest", pos="above", gap=5)
    c.text(f(3.4, 0.5), "the amount follows", pos="center", color=USED)
    lines(c, 2.75, 5.2, "what the rest demands", "jumps at once (dashed)", color="muted")
