"""P3, Chapter 9, fig:ice-clapeyron. One equation in four steps, from 1834 to 1878."""

from _p3_09 import HEAT, ICE, STEAM, WORK, page, words

from chb.figlib import FULL, figure

STEPS = (("1834", "Clapeyron", ("the slope of the line,", "with an unknown", "function $C(t)$"), STEAM), ("1849", "J. Thomson", ("pressure must lower", "the melting point", "of ice"), ICE),
         ("1850", "Clausius", ("$C$ is the absolute", "temperature, times", "a constant"), HEAT), ("1878", "Gibbs", ("the potential, and", "how many quantities", "you may choose"), WORK))


@figure("p3-09-clapeyron-1834", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="A line of time with four marks: 1834 Clapeyron, the slope of the line with an unknown function; 1849 James Thomson, pressure must lower the melting point of ice; 1850 Clausius, the function is the absolute temperature; 1878 Gibbs, the potential and the count of freedoms.")
def time(c):
    page(c, FULL, 2.3)
    c.arrow((0.1, 3.7), (13.4, 3.7), color="muted", width=1.6)
    for k, (year, name, lines, col) in enumerate(STEPS):
        x = 1.7 + 3.35 * k
        c.circle((x, 3.7), 0.15, n=30, fill=col, color="white", width=1.0)
        words(c, x, 4.35, year, col, size="normalsize")
        words(c, x, 4.95, name, size="normalsize")
        for j, t in enumerate(lines):
            words(c, x, 2.95 - 0.5 * j, t, size="small")
    words(c, 0.1, 0.5, "not to scale", "mutedtext", pos="right", size="footnotesize")
