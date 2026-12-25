"""I2, Chapter 6, fig:spn-check-shift. Two spectra of a tube inside a tube, one with nickel and one with manganese."""

from _i2_06 import INSIDE, TWIN, molar, page, peak, say, shift
from chb.figlib import FULL, figure


@figure("i2-06-check-read-the-shift", size=(FULL, 2.0), aspect="auto", kind="spectrum",
        alt="Two spectra with the same scale, A and B. In each a small line stands at 0. In A the tall line stands at 1.26 ppm. In B the tall line stands at 0.37 ppm.")
def check_read_the_shift(c):
    page(c, FULL, 2.0)
    x = lambda ppm: 11.9 - 7.2 * ppm
    for y, letter, metal in ((2.95, "A", "Mn"), (0.95, "B", "Ni")):
        move = shift(molar(TWIN[metal])[-1][1], 20)
        lines = ((0, 0.6), (move, 1.5))
        c.path([(1.2 + 0.01 * k, y + sum(peak(1.2 + 0.01 * k, x(p), 0.045, tall) for p, tall in lines)) for k in range(1191)], color=INSIDE, width=1.2)
        say(c, 0.4, y + 0.3, letter, bold=True)
        say(c, x(move) + 0.3, y + 1.15, f"{move:.2f} ppm", pos="right")
        say(c, x(0) + 0.2, y + 0.5, "inside", pos="right", small=True)
    for k in range(0, 15, 2):
        c.segment((x(k / 10), 0.95), (x(k / 10), 0.83), width=0.9)
        say(c, x(k / 10), 0.5, f"{k / 10:.1f}" if k else "0", small=True)
    say(c, 13.3, 0.5, "ppm", pos="left", small=True, hue="muted")
