"""P5, Chapter 7, fig:ram-ruler-table. The nine new lines of three gases with three lamps."""

from _p5 import SHAKE, STRUT, page, tint
from _p5_07 import BLUE, CO, GREEN, N2, O2, VIOLET, comes_out

from chb.figlib import figure

LAMPS, GASES = ((VIOLET, "violet", "404.7"), (BLUE, "blue", "435.8"), (GREEN, "green", "532.0")), ((O2, "O$_2$"), (CO, "CO"), (N2, "N$_2$"))
ROWS = [[round(comes_out(nm, step), 1) for step, _ in GASES] for nm, *_ in LAMPS]
assert ROWS == [[431.9, 443.1, 446.8], [467.5, 480.7, 485.1], [580.0, 600.5, 607.3]]


@figure("p5-07-lab-two-lamps-table", size=(5.3, 1.75), kind="drawing",
        alt="A table of wavelengths in nanometres. Violet lamp, 404.7: oxygen 431.9, carbon monoxide 443.1, nitrogen 446.8, distance 15. Blue lamp, 435.8: 467.5, 480.7, 485.1, distance 18. Green lamp, 532.0: 580.0, 600.5, 607.3, distance 27.")
def table(c):
    page(c, 5.3, 1.75)
    for x, words in ((1.6, "lamp, nm"), (5.0, GASES[0][1]), (7.2, GASES[1][1]), (9.4, GASES[2][1]), (12.0, "O$_2$ to N$_2$")):
        c.text((x, 4.0), STRUT + words, size="small", color="mutedtext")
    c.segment((0.3, 3.65), (13.2, 3.65), width=0.8)
    for k, ((_, name, number), row) in enumerate(zip(LAMPS, ROWS, strict=True)):
        y = 3.05 - 1.05 * k
        if k % 2 == 0:
            c.polygon([(0.3, y - 0.5), (13.2, y - 0.5), (13.2, y + 0.5), (0.3, y + 0.5)], fill=tint("accent", 0.94), color=None)
        c.text((0.6, y), STRUT + name, pos="right", gap=0)
        c.text((3.1, y), STRUT + number, pos="left", gap=0)
        for x, nm in zip((5.0, 7.2, 9.4), row, strict=True):
            c.text((x, y), STRUT + f"{nm:.1f}")
        c.text((12.0, y), STRUT + f"{row[2] - row[0]:.0f}", color=SHAKE)
