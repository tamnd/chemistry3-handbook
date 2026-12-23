"""A2, Chapter 5, fig:ifr-zone-window. Ethanol as a film, computed from measured numbers, with a window on the left end. The moving figure is interactive/zone-window."""

from _a2_05 import FULL, INK, WIDTH, Curve, film, frame, page, shade, text

from chb.figlib import figure

H = 3.0


@figure("a2-05-zone-window", size=(FULL, H), kind="spectrum",
        alt="The curve of ethanol from 4000 to 600. A window stands over the part from 4000 to 2500, with a wide valley and narrow ones beside it, and the rest is grey. Words above the window name the zone and two questions.")
def window(c):
    page(c, FULL, H)
    s = Curve(c, (0.3, WIDTH - 0.3, 1.2, 5.3), film("ethanol", 8), 4000, 600, (4000, 3500, 3000, 2500, 2000, 1500, 1000), "wavenumber in cm$^{-1}$")
    shade(c, s.x(2500), s.x(600), 1.21, 5.3)
    frame(c, s.x(4000), s.x(2500), 1.2, 5.3, color=INK, width=1.8)
    text(c, 0.3, 7.15, "O-H, N-H and C-H", pos="right", gap=0, size="normalsize")
    text(c, 0.3, 6.45, "Is a wide valley there? Is there a needle left of 3000?", pos="right", gap=0, size="small")
    text(c, 0.3, 5.85, "Here: a wide O-H near 3340, and C-H only right of 3000.", pos="right", gap=0, size="small")
