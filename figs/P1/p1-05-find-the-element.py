"""P1, Chapter 5, fig:lin-find-the-element. An unknown spectrum and the codes of three elements under it. The still picture
of interactive/find-the-element; the unknown lamp holds hydrogen and helium."""

from _p1_05 import CODES, NAMES, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

MIX = CODES["H"] + CODES["He"]
NEAR = [(a, b) for a, _ in MIX for b, _ in CODES["Ne"] if abs(a - b) < 1.0]
assert NEAR == [(587.56, 588.19)]


@figure("p1-05-find-the-element", size=(FULL, 2.5), kind="spectrum", aspect="auto",
        alt="Above, the spectrum of an unknown lamp with twelve lines. Below, the codes of hydrogen, neon and helium. All "
            "lines of hydrogen and all lines of helium stand under a line of the lamp. Of the sixteen lines of neon only "
            "one, near 588 nanometres, does.")
def find_the_element(c):
    x0, x1 = 2.2, 13.3
    Strip(c, x0, x1, 3.0, 4.0).ground().lines(MIX, width=1.6)
    c.text((x0 - 0.15, 3.5), "a lamp", pos="left", gap=0)
    for i, el in enumerate(("H", "Ne", "He")):
        y = 2.0 - 0.85 * i
        s = Strip(c, x0, x1, y, y + 0.62).ground().lines(CODES[el], width=1.6)
        c.text((x0 - 0.15, y + 0.31), NAMES[el], pos="left", gap=0)
    s.scale()
