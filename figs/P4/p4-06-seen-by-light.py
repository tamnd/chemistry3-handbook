"""P4, Chapter 6, fig:nev-seen-by-light. An invented record of light after a flash."""

from _p4_06 import FULL, GREY, HIDDEN, frame, math, page, tint, UNDER

from chb.figlib import figure

NOISE = (0.6, -0.9, 0.2, 1.1, -0.4, -1.2, 0.8, 0.3, -0.7, 1.0, -0.2, 0.5, -1.0, 0.9, 0.1, -0.6, 1.2, -0.3, 0.4, -0.8)
amount = lambda t: 0 if t < 0 else math.exp(-t / 20)   # noqa: E731
assert round(amount(20), 2) == 0.37


@figure("p4-06-seen-by-light", size=(FULL, 2.5), kind="graph",
        alt="The light taken in against the time from minus 20 to 100 millionths of a second. A grey band around zero is the noise. At time zero the flash: the points jump to 1 "
            "and fall along a curve. A broken line marks 0.37 at 20 millionths of a second. After about 80 the points lie in the band.")
def light(c):
    page(c, FULL, 2.5)
    f = frame(c, (-20, 100), (-0.1, 1.1), (1.0, 0.9, 12.4, 5.5))
    c.path([f(-20, -0.05), f(100, -0.05), f(100, 0.05), f(-20, 0.05)], closed=True, color=None, fill=tint(GREY, 0.75), layer=UNDER)
    f.axes("t", "\\text{light taken in (parts of the top)}", "µs", "", xticks=(0, 20, 40, 60, 80, 100), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], yat=-20, xat=-0.1, over=0.3)
    f.curve(amount, 0, 100, color=HIDDEN, width=1.3)
    for i in range(38):
        t = -18.5 + 3 * i
        c.point(f(t, amount(t) + 0.03 * NOISE[i % 20]), color=HIDDEN, hollow=True, r=1.7)
    c.helper(f(20, -0.1), f(20, amount(20)))
    c.helper(f(-20, amount(20)), f(20, amount(20)))
    c.label(f(20, amount(20)), "0.37", pos="above right", gap=4, color=HIDDEN, tick=True)
    c.text(f(0, 1.0), "flash", pos="left", gap=8)
    c.text(f(90, 0.08), "noise", pos="above", gap=3, color=GREY)
    c.text(f(70, 0.85), "invented", pos="center", color="muted")
