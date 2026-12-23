"""P4, Chapter 13, fig:jum-push-the-mixture. The way home for three mixtures of the example."""

from _p4_13 import FORWARD, FULL, HIDDEN, USED, frame, math, page, rate_home

from chb.figlib import figure

CASES = ((0.10, HIDDEN), (1.0, USED), (4.0, FORWARD))  # mmol/L
TAUS = [1e6 / rate_home(s / 1000) for s, _ in CASES]
assert [round(t) for t in TAUS] == [909, 500, 200]


@figure("p4-13-push-the-mixture", size=(FULL, 2.75), kind="graph",
        alt="Three exponentials of what is left of a push against time up to 2.5 milliseconds. The more A and B, the faster the fall. A dashed line at 37 percent meets them at 909, 500 and 200 "
            "microseconds.")
def push(c):
    page(c, FULL, 2.75)
    f = frame(c, (0, 2500), (0, 100), (1.2, 1.05, 11.9, 5.95))
    f.axes("t", "\\mathrm{left\\ of\\ the\\ push}", "µs", "\\%", xticks=range(0, 2501, 500), xticklabels=["0", "500", "1{,}000", "1{,}500", "2{,}000", "2{,}500"],
           yticks=(0, 25, 50, 75, 100), over=0.3)
    f.curve(lambda t: 36.8, 0, 2500, color="muted", width=1.0, dash="dashed")
    c.text(f(2480, 41), "37 percent", pos="left", gap=0, color="muted")
    for (s, colour), tau in zip(CASES, TAUS, strict=True):
        f.curve(lambda t, a=tau: 100 * math.exp(-t / a), 0, 2500, color=colour, width=2.0, n=300)
        c.point(f(tau, 36.8), color=colour, r=2.2)
    c.text(f(1020, 88), "[A] + [B] in mmol/L, and $\\tau$:", pos="right", gap=0)
    for i, ((s, colour), tau) in enumerate(zip(CASES, TAUS, strict=True)):
        c.text(f(1080, 78 - 9 * i), f"{s:.2g}: {tau:.0f} µs" if s < 1 else f"{s:.1f}: {tau:.0f} µs", pos="right", gap=0, color=colour)
