"""S13, Chapter 1, fig:ray-plate-pulls. The ray between two plates: no charge, plus above, plus below."""

from _s13_01 import ELECTRON, FULL, GLOW, bend, cathode, figure, page, plate, tube


@figure("s13-01-plate-pulls", size=(FULL, 1.55), kind="apparatus",
        alt="Three tubes with a blue ray between two plates. Left, plates without charge: the ray goes straight. Middle, upper plate "
            "plus: the ray bends up. Right, lower plate plus: the ray bends down by the same amount.")
def pulls(c):
    page(c, FULL, 1.55)
    y = 2.1
    for k, (s, words) in enumerate(((0, "no voltage"), (1, "plus above"), (-1, "plus below"))):
        x = 0.65 + 4.45 * k
        end = tube(c, x, y, long=3.85, neck=0.62, belly=1.02, glow=False)
        cathode(c, x + 0.25, y, h=0.4, sign=False)
        plate(c, x + 0.85, x + 2.05, y + 0.34, 0.18, s, 4)
        plate(c, x + 0.85, x + 2.05, y - 0.52, 0.18, -s, 4)
        stop = end - 0.09 - (0.12 if s else 0)
        pts = bend(x + 0.85, x + 2.05, y, 0.24 * s, stop)
        c.path([(x + 0.37, y), *pts], color=ELECTRON, width=1.4)
        c.circle(pts[-1], 0.13, color=GLOW, fill=GLOW, width=0.4)
        c.text((x + 1.45, 0.62), words, pos="center")
