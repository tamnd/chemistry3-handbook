"""M3, Chapter 6, fig:jnc-sixty. The forward current of the ideal junction at 300 K with powers of ten: 59.5 mV for each."""

from _m3_06 import ELECTRON, FULL, HOLE, VT, figure, math, note, np, page, pl, say

STEP = VT * math.log(10)
assert round(1000 * STEP, 1) == 59.5


@figure("m3-06-sixty-millivolts", size=(FULL, 3.1), kind="graph",
        alt="The current in units of the small stream, from 0.1 to a million, against a forward voltage from 0 to 0.36 volt. After a short bend at the left end the curve is a straight line. "
            "Stairs below the line show that each step up by a factor of ten is 59.5 millivolts wide.")
def straight(c):
    page(c, FULL, 3.1)
    f = pl.Frame(c, (0, 0.37), (-1, 6.2), box=(1.9, 1.5, 12.6, 6.8))
    f.axes(x="", y="", xticks=[0, 0.1, 0.2, 0.3], xticklabels=["0", "0.1", "0.2", "0.3"], yticks=list(range(-1, 7)), yticklabels=["0.1", "1", "10"] + [rf"$10^{k}$" for k in range(2, 7)])
    us = np.concatenate([np.linspace(0.0025, 0.03, 60), np.linspace(0.031, 6.05 * STEP, 60)])
    c.path([f(u, math.log10(math.exp(u / VT) - 1)) for u in us], color=ELECTRON, width=2.0)
    for k in range(2, 6):
        a, b = f(k * STEP, k), f((k + 1) * STEP, k)
        c.path([tuple(a), tuple(b), tuple(f((k + 1) * STEP, k + 1))], color=HOLE, width=1.2)
    p = f(2.5 * STEP, 2)
    say(c, p[0], p[1] - 0.35, "59.5 mV")
    say(c, f(4 * STEP, 0)[0] + 0.15, f(0, 3.5)[1], "ten times", pos="right")
    say(c, 7.2, 0.4, "forward voltage / V")
    say(c, 0.3, 7.45, r"current / $I_0$", pos="right")
    note(c, 12.8, 7.45, "model, 300 K")
