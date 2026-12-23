"""S2, Chapter 8, fig:six-grow-an-arm. The way through the air and the star that comes out. The moving picture has the same rule."""

from _s2 import CM, INK, Art, box, page
from _s2_08 import bend, flake, grown, hexagon

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-08-grow-an-arm", size=(FULL, 3.6), kind="drawing",
        alt="Three columns with the numbers 1 to 3. In each a small plate falls through three fields of air, dark blue for much water and "
            "light blue for less, and at the foot is the star that comes out. 1: dark, dark, light: long arms with branches and wide tips. 2: "
            "light, dark, dark: wide at the start, then thin with branches. 3: light, light, light: short wide arms.")
def grow_an_arm(c):
    page(c, FULL, 3.6)
    a, h = Art(c), CM * 3.6 - 0.05
    for k, ways in enumerate(((1, 1, 0), (0, 1, 1), (0, 0, 0))):
        x = 0.05 + 4.54 * k
        a.shape(box(x, 0.05, x + 4.28, h, 0.3), "#F4FAFD", "#C9B99C", 1.0)
        for j, much in enumerate(ways):
            y = h - 1.95 - 1.05 * j
            a.shape(box(x + 0.9, y, x + 3.4, y + 0.98, 0.06), "#7FB4DC" if much else "#CFE8F5", "#4F9FC4", 1.0)
        for y in (h - 1.05, h - 2.1, h - 3.15):
            bend(a, [(x + 2.14, y - 0.03), (x + 2.17, y - 0.4), (x + 2.14, y - 0.8)], "#24406B", 2.2)
        hexagon(Art(c, (x + 2.14, h - 0.5)), 0.34)
        flake(Art(c, (x + 2.14, 2.2), 1.45), grown(ways), plate=0.28)
        c.circle((x + 0.5, h - 0.5), 0.36, fill=INK, color=None, layer=MAIN)
        c.text((x + 0.5, h - 0.5), rf"\textbf{{{k + 1}}}", color="white", size="Large")
