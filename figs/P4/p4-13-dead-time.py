"""P4, Chapter 13, fig:jum-dead-time. What 1 ms hides of three reactions, on a linear and on a logarithmic axis."""

from _p4_13 import FORWARD, FULL, GREY, HIDDEN, UNDER, USED, frame, math, page, tint

from chb.figlib import figure

DEAD = 1.0                                             # ms
KS = ((0.100, FORWARD, "100"), (0.693, USED, "693"), (3.0, HIDDEN, "3{,}000"))          # 1/ms
assert [round(math.exp(-k * DEAD), 2) for k, *_ in KS] == [0.90, 0.50, 0.05]


@figure("p4-13-dead-time", size=(FULL, 2.9), kind="graph",
        alt="Two graphs over 3 milliseconds with the first millisecond in grey. Left the amount: of the slow reaction 90 percent are left at the first look, of the middle one "
            "50, of the fast one 5. Right the logarithm: three straight lines, dashed in the grey part and full after it, with the same slope before and after.")
def dead(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 3), (0, 100), (0.95, 1.05, 5.75, 5.9))
    g = frame(c, (0, 3), (-2, 0), (7.6, 1.05, 12.2, 5.9))
    for h, lo, hi in ((f, 0, 100), (g, -2, 0)):
        c.polygon([h(0, lo), h(DEAD, lo), h(DEAD, hi), h(0, hi)], fill=tint(GREY, 0.75), color=None, layer=UNDER)
    f.axes("t", "\\mathrm{left}", "ms", "\\%", xticks=(0, 1, 2, 3), yticks=(0, 50, 100), over=0.25)
    g.axes("t", "\\mathrm{left,\\ powers\\ of\\ ten}", "ms", "\\%", xticks=(0, 1, 2, 3), yticks=(-2, -1, 0), yticklabels=["1", "10", "100"], over=0.25)
    for k, colour, _ in KS:
        e = min(3, 4.605 / k)
        for h, fn in ((f, lambda t, k=k: 100 * math.exp(-k * t)), (g, lambda t, k=k: -k * t / math.log(10))):
            top = 3 if h is f else e
            h.curve(fn, 0, DEAD, color=colour, width=1.1, dash="dashed")
            h.curve(fn, DEAD, top, color=colour, width=2.2)
    c.label(g(2.4, -0.30), "100", pos="center", color=FORWARD)
    c.label(g(2.55, -0.55), "693", pos="center", color=USED)
    c.label(g(1.72, -1.72), "3{,}000\\ \\mathrm{per\\ second}", pos="right", gap=0, color=HIDDEN)
    for k, colour, words in KS:
        c.point(f(DEAD, 100 * math.exp(-k * DEAD)), color=colour, r=2.0)
    c.text((0.95, 0.12), "grey: hidden in the dead time", pos="right", gap=0, color="muted")
