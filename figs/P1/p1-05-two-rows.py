"""P1, Chapter 5, fig:lin-two-rows. The lines of the ion He+ that end on its level 4, computed with Z = 2, over the lines of
hydrogen that end on the level 2. Every second line of the ion falls almost on a line of hydrogen."""

from _p1_05 import AIR, BALMER, CODES, EHE, HC, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

ION = {n: HC / (EHE * (1 / 16 - 1 / n ** 2)) / AIR for n in range(6, 13)}      # nm in air
assert [round(w, 1) for w in ION.values()] == [656.0, 541.1, 485.9, 454.1, 433.9, 420.0, 410.0]
for _n, _w in zip((6, 8, 10, 12), BALMER, strict=True):
    assert 0.1 < _w - ION[_n] < 0.4


@figure("p1-05-two-rows", size=(FULL, 1.85), kind="spectrum",
        alt="Two strips of a spectrum from 400 to 680 nanometres. The upper one has seven lines of the helium ion. The lower one "
            "has the four lines of hydrogen at 656, 486, 434 and 410 nanometres. Each line of hydrogen has a line of the ion "
            "above it, joined by a dashed line, and between two of them the ion has one line more.")
def two_rows(c):
    x0, x1 = 1.3, 12.8
    s = Strip(c, x0, x1, 2.35, 3.25, lo=400, hi=680).ground().lines([(w, 0.9) for w in ION.values()], width=1.8)
    h = Strip(c, x0, x1, 0.8, 1.7, lo=400, hi=680).ground().lines([(w, 0.9) for w, _ in CODES["H"]], width=1.8)
    c.label((x0, 2.8), r"\mathrm{He^{+}}", pos="left", gap=6)
    c.label((x0, 1.25), r"\mathrm{H}", pos="left", gap=6)
    for n, w in ION.items():
        if n % 2 == 0:
            c.segment((s.x(w), 2.33), (h.x(w), 1.72), color="muted", width=0.6, dash="dashed")
    h.scale(ticks=range(400, 681, 50))
