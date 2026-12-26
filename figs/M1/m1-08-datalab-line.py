"""M1, Chapter 8, fig:cei-lab. Empty paper for the line of the lab, with 1000/T below and the temperatures above."""

from _m1_08 import FULL, W, figure, graph, page, words


@figure("m1-08-datalab-line", size=(FULL, 3.2), kind="graph",
        alt="Empty squared paper. The lower scale is 1000 divided by the temperature, from 1.4 to 3.4. The upper scale has 400, 300, 200, 100 and 25 degrees Celsius. The side scale goes from minus 16 to 2.")
def f(c):
    page(c, FULL, 3.2)
    xt, yt = [round(1.4 + 0.2 * k, 1) for k in range(11)], list(range(-16, 3, 2))
    g = graph(c, (1.4, 3.4), (-16, 2), (1.4, 1.15, W - 0.5, 6.7), xt, yt, "$1000/T$ (T in kelvin)", "", grid=True)
    c.segment(g(1.4, 0), g(3.4, 0), color="ink", width=0.9)
    for t in (400, 300, 200, 100, 25):
        x, y = g(1000 / (t + 273.15), 2)
        c.segment((x, y - 0.1), (x, y + 0.1), color="ink", width=1.2)
        words(c, x, y + 0.38, f"{t} °C")
    words(c, *(g(1.45, -15) + (0.05, 0)), r"$\ln([\mathrm{M}]_\mathrm{eq}/c_\mathrm{pure})$", "mutedtext", "right")
