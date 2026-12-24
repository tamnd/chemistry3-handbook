"""F7, Chapter 9, fig:see-weaker. Green light in, changed light out, and the difference of the two wavenumbers."""

from _f7 import page
from _f7_08 import SHAKE
from _f7_09 import pair, wave

from chb.figlib import FULL, figure

COLOURS = "real"
GREEN, YELLOW = "#15803D", "#A16207"
IN, OUT = 18797, 17409


@figure("f7-09-light-that-comes-back-weaker", size=(FULL, 2.7), kind="drawing",
        alt="Left: a green wave of 18,797 per centimetre comes from the left to a molecule of carbon dioxide and goes on to the right. A small part leaves upward with 17,409. The molecule shakes. Right: two bars with these two numbers. The second bar is shorter by 1388, and this is the place of the vibration.")
def raman(c):
    page(c, FULL, 2.7)
    wave(c, (0.4, 2.6), (3.0, 2.6), GREEN, 0.17, 7, 2.0)
    wave(c, (4.6, 2.6), (7.6, 2.6), GREEN, 0.17, 8, 2.0)
    spots = pair(c, (3.8, 2.6), "OCO", 90, 0.62, 0.26)
    for p, s in zip(spots, (-1, 0, 1), strict=True):
        if s:
            c.arrow((p[0], p[1] + s * 0.28), (p[0], p[1] + s * 0.7), color=SHAKE, width=1.6)
    wave(c, (4.35, 3.3), (5.7, 5.4), YELLOW, 0.1, 6, 1.2)
    c.text((1.6, 3.3), "18,797", color=GREEN)
    c.text((5.9, 5.55), "17,409", pos="right", gap=0, color=YELLOW)
    c.text((1.6, 1.85), "green light", size="small", color="mutedtext")
    c.text((6.2, 1.85), "most of it", size="small", color="mutedtext")
    c.text((5.45, 4.35), "a tiny part", pos="right", gap=0, size="small", color="mutedtext")
    y = [0.9 + (v - 16000) * 1.55e-3 for v in (16000, IN, OUT)]
    for x, top, words, color in ((9.6, y[1], "in", GREEN), (11.0, y[2], "out", YELLOW)):
        c.segment((x, y[0]), (x, top), color=color, width=9)
        c.segment((x - 0.3, y[0] + 0.45), (x + 0.3, y[0] + 0.62), color="white", width=3)
        c.text((x, 0.5), words, size="small")
    c.segment((9.6, y[1]), (12.0, y[1]), color="muted", width=0.8)
    c.segment((11.2, y[2]), (12.0, y[2]), color="muted", width=0.8)
    c.arrow((11.8, y[1]), (11.8, y[2]), color=SHAKE, width=1.6)
    c.text((12.0, (y[1] + y[2]) / 2), str(IN - OUT), pos="right", gap=0)
    c.label((10.5, 6.3), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small", color="mutedtext")
    assert IN - OUT == 1388
