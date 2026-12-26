"""I2, Chapter 6, fig:spn-two-lines. The line of the marker without a complex, and with nickel outside the narrow tube."""

from _i2_06 import INSIDE, TWIN, molar, page, peak, say, shift
from chb.figlib import FULL, figure


@figure("i2-06-two-lines-where-one-was", size=(FULL, 2.4), aspect="auto", kind="spectrum",
        alt="Two spectra on a scale that grows to the left. Above, without a complex, one line. Below, with a nickel complex in the outer tube, a small line at the old place and a tall one 0.37 ppm further to the left, 148 hertz at 400 megahertz.")
def two_lines_where_one_was(c):
    page(c, FULL, 2.4)
    move = shift(molar(TWIN["Ni"])[-1][1], 20)
    x = lambda ppm: 9.8 - 9.0 * ppm
    for y, lines in ((3.7, ((0, 1.7),)), (0.95, ((0, 0.65), (move, 1.7)))):
        xs = [3.9 + 0.01 * k for k in range(781)]
        c.path([(u, y + sum(peak(u, x(p), 0.045, tall) for p, tall in lines)) for u in xs], color=INSIDE, width=1.2)
    say(c, 0.2, 4.3, "no complex", pos="right")
    say(c, 0.2, 1.95, "nickel in the", pos="right")
    say(c, 0.2, 1.45, "outer tube", pos="right")
    say(c, x(0) + 0.15, 1.75, "inside", pos="right")
    say(c, x(move) - 0.25, 2.4, "outside", pos="left")
    c.arrow((x(move), 2.95), (x(0), 2.95), color="ink", width=1.0, both=True)
    say(c, (x(0) + x(move)) / 2, 3.25, f"{move:.2f} ppm = {400 * move:.0f} Hz")
    for k in range(-1, 7):
        c.segment((x(k / 10), 0.95), (x(k / 10), 0.83), width=0.9)
        if k % 2 == 0:
            say(c, x(k / 10), 0.5, f"{k / 10:.1f}" if k else "0", small=True)
    say(c, 13.3, 0.5, "ppm", pos="left", small=True, hue="muted")
