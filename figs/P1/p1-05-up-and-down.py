"""P1, Chapter 5, fig:lin-up-and-down. The same two levels give a bright line when the electron goes down and a dark line
when it goes up."""

from _p1_05 import CODES, Strip, colour, wave

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

RED = colour(656)


@figure("p1-05-up-and-down", size=(FULL, 2.6), kind="spectrum",
        alt="Two drawings. On the left an electron goes down from level 3 to level 2 and a red packet leaves; below is a dark "
            "strip with one bright red line at 656 nanometres. On the right a red packet arrives and an electron goes up "
            "from level 2 to level 3; below is a full rainbow with one dark line at the same place.")
def up_and_down(c):
    for x0, head, down in ((0.0, "down: the atom gives light", True), (7.4, "up: the atom takes light", False)):
        c.text((x0 + 2.95, 4.75), head, pos="center")
        for y, n in ((2.0, 2), (4.0, 3)):
            c.segment((x0 + 0.9, y), (x0 + 3.1, y), color="ink", width=1.4)
            c.label((x0 + 0.9, y), f"n = {n}", pos="left", gap=4, size="footnotesize")
        a, b = (3.85, 2.13) if down else (2.15, 3.87)
        c.arrow((x0 + 2.0, a), (x0 + 2.0, b), color="ink", width=1.2)
        c.circle((x0 + 2.0, 4.0 if down else 2.0), 0.12, color="#1D4ED8", width=1.0, fill="#FFFFFF")
        c.circle((x0 + 2.0, 2.0 if down else 4.0), 0.12, color=None, fill="#1D4ED8")
        if down:
            wave(c, x0 + 2.6, x0 + 4.9, 3.0, 0.13, 0.5, color=RED, width=1.3)
            c.arrow((x0 + 4.88, 3.0), (x0 + 5.3, 3.0), color=RED, width=1.3)
        else:
            wave(c, x0 + 2.75, x0 + 5.4, 3.0, 0.13, 0.5, color=RED, width=1.3)
            c.arrow((x0 + 2.77, 3.0), (x0 + 2.35, 3.0), color=RED, width=1.3)
        s = Strip(c, x0, x0 + 5.9, 0.45, 1.15)
        if down:
            s.ground().lines(CODES["H"][:1], width=2.0)
        else:
            s.band().dark([656.28], width=1.8)
        s.scale((400, 500, 600, 700), words=False)
    c.text((6.65, -0.1), "wavelength in nm", pos="below", gap=6)
