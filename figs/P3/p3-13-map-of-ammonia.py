"""P3, Chapter 13, fig:sqz-map-of-ammonia. Ammonia at balance against the pressure for six temperatures."""

from _p3_13 import ATM, HOT, WARM, page, ph, share, words

from chb.figlib import FULL, figure

COLOURS = "real"
assert round(100 * share(823.15, 200 * ATM)) == 12 and abs(100 * share(HOT, 100 * ATM) - 16.35) < 0.2


@figure("p3-13-map-of-ammonia", size=(FULL, 3.6), kind="graph",
        alt="A map with the pressure from 0 to 300 atmospheres and the share of ammonia from 0 to 70 percent. Six curves "
            "climb and bend, the highest for 300 degrees Celsius, the lowest for 550. A cross marks the measured point of "
            "1923 at 100 atmospheres and 16.35 percent, on the line for 450 degrees.")
def map_of_ammonia(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (0, 300), (0, 70), box=(1.6, 1.05, 11.2, 8.3))
    f.axes("p", "\\text{ammonia}", "atm", "percent", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 10, 20, 30, 40, 50, 60, 70))
    for t, colour in WARM.items():
        ps = [0.01] + [1.5 * k for k in range(1, 201)]
        f.curve((ps, [100 * share(t + 273.15, p * ATM) for p in ps]), color=colour, width=1.8)
        words(c, f(300, 100 * share(t + 273.15, 300 * ATM)), f"{t} °C", pos="right", color=colour, gap=5)
    x, y = f(100, 16.35)
    for s in (-1, 1):
        c.segment((x - 0.15, y - 0.15 * s), (x + 0.15, y + 0.15 * s), color="ink", width=1.6)
    words(c, f(105, 13.6), "1923", pos="right", gap=0)
