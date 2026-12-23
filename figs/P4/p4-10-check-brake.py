"""P4, Chapter 10, fig:whl-check-brake. Three invented runs of one chain, each with another substance."""

from _p4_10 import BACK, FULL, GREY, frame, math, np, page

from chb.figlib import figure

T = np.linspace(0, 10, 161)


def after_wait(t, wait=4.0, soft=0.12):
    return soft * math.log(1 + math.exp((t - wait) / soft)) if t < 9.9 * soft + wait else t - wait


def slowed(t):
    return 5.2 * (1 - math.exp(-t / 6.0))


@figure("p4-10-check-brake", size=(FULL, 2.3), kind="graph",
        alt="Three graphs of product against time with the same dashed free run. A: nothing for four units of time, then a line as steep as the free "
            "one. B: slower from the start and flatter and flatter, without a wait. C: the line lies on the free run. All are invented.")
def check(c):
    page(c, FULL, 2.3)
    for i, (name, g) in enumerate((("A", after_wait), ("B", slowed), ("C", lambda t: t))):
        x0 = 0.55 + 4.6 * i
        f = frame(c, (0, 10), (0, 10), (x0, 0.9, x0 + 3.1, 4.5))
        f.axes("t", "\\text{product}", "", "", xticks=(), yticks=(), over=0.25)
        f.curve((T, [g(t) for t in T]), color=BACK, width=1.8)
        f.curve(lambda t: t, 0, 10, color=GREY if name != "C" else "ink", dash="dashed", width=0.9)
        c.text((x0 + 0.4, 3.6), name, pos="right", gap=0, color=BACK)
    c.text((13.35, 0.25), "invented", pos="left", gap=0, color="muted")
