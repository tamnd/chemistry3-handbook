"""P2, Chapter 4, fig:why-problem-read-lines. The Gibbs energy of three made-up changes against the temperature."""

from _p2_04 import SURR, WATER

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

LINES = (("A", 60, 0.150, SURR), ("B", -80, -0.160, "accent"), ("C", -20, 0.050, WATER))
assert [round(h / s) for _, h, s, _ in LINES] == [400, 500, -400]
assert [[h - t * s < 0 for _, h, s, _ in LINES] for t in (300, 700)] == [[False, True, True], [True, False, True]]


@figure("p2-04-problem-read-lines", size=(FULL * 0.9, 2.45), aspect="auto", kind="graph",
        alt="Three straight lines of the Gibbs energy change against the temperature from 0 to 800 kelvin. A starts at plus 60 and "
            "crosses zero at 400. B starts at minus 80 and crosses zero at 500. C starts at minus 20 and falls slowly.")
def problem_read_lines(c):
    pl.plot_frame(c, 0, 800, -100, 80, x="T", y="\\Delta G", xunit="K", yunit="kJ/mol",
                  xticks=(0, 100, 200, 300, 400, 500, 600, 700, 800), yticks=(-100, -80, -60, -40, -20, 0, 20, 40, 60, 80))
    for y in range(-80, 81, 20):
        c.segment((0, y), (800, y), color="ink" if y == 0 else "light", width=0.9 if y == 0 else 0.4)
    for x in range(100, 801, 100):
        c.segment((x, -100), (x, 80), color="light", width=0.4)
    for word, h, s, colour in LINES:
        c.segment((0, h), (800, h - 800 * s), color=colour, width=1.6)
    for word, x, y, colour in (("A", 130, 52, SURR), ("B", 150, -67, "accent"), ("C", 650, -43, WATER)):
        c.text((x, y), word, pos="center", color=colour)
