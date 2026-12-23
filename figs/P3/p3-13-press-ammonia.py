"""P3, Chapter 13, fig:sqz-press-ammonia. Ammonia at balance against the pressure for 450 °C."""

from _p3_13 import ATM, HOT, WARM, dot, page, ph, share, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-13-press-ammonia", size=(FULL, 3.4), kind="graph",
        alt="The share of ammonia at balance against the pressure from 0 to 300 atmospheres for ideal gases at 450 degrees "
            "Celsius. The line climbs steeply at first and then bends. At 100 atmospheres it is at 16.2 percent, at 300 at "
            "32.0. Two thin lines show 400 and 500 degrees.")
def press_ammonia(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 300), (0, 60), box=(1.6, 1.05, 11.0, 7.6))
    f.axes("p", "\\text{ammonia}", "atm", "percent", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 10, 20, 30, 40, 50, 60))
    for t in (400, 450, 500):
        xs = [0.01] + [3 * k for k in range(1, 101)]
        f.curve((xs, [100 * share(t + 273.15, p * ATM) for p in xs]), color=WARM[t], width=2.2 if t == 450 else 0.9)
        words(c, f(300, 100 * share(t + 273.15, 300 * ATM)), f"{t} °C", pos="right", color=WARM[t], gap=5)
    y = 100 * share(HOT, 100 * ATM)
    assert round(y, 1) == 16.2
    c.path([f(100, 0), f(100, y), f(0, y)], color="muted", width=0.8, dash="dashed")
    dot(c, f(100, y), WARM[450], r=0.11)
    words(c, f(100, y), "16.2", pos="above left", gap=4, color=WARM[450])
