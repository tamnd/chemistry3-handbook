"""A2, Chapter 3, fig:twp-look-here. Twenty molecules on a balance: ten light ones on the left, ten heavy ones on the right."""

from _a2_03 import FULL, GREY, STEEL, STRUT, balls, figure, np, page


@figure("a2-03-look-here-first", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="A balance with two pans. Ten molecules of bromomethane lie on the left pan and ten on the right pan. The bromine "
            "atoms on the right have a dark ring. The right side hangs a little lower.")
def look_here_first(c):
    page(c, FULL, 2.75)
    x0, y0, half, drop = 6.73, 5.6, 4.0, 0.22
    c.polygon([(x0 - 1.3, 0.35), (x0 + 1.3, 0.35), (x0 + 1.0, 0.65), (x0 - 1.0, 0.65)], color="ink", width=0.9, fill=STEEL)
    c.segment((x0, 0.65), (x0, y0), color="ink", width=3.0)
    c.segment((x0 - half, y0 + drop), (x0 + half, y0 - drop), color="ink", width=3.0)
    c.circle((x0, y0), 0.16, color="ink", fill="white", width=1.2)
    for side, heavy in ((-1, False), (1, True)):
        x, top = x0 + side * half, y0 - side * drop
        pan = top - 3.9
        for d in (-1, 1):
            c.segment((x, top), (x + d * 2.35, pan), color=GREY, width=0.9)
        c.path([(x + 2.35 * t, pan - 0.32 * (1 - t * t)) for t in np.linspace(-1, 1, 25)], color="ink", width=1.6)
        for k in range(10):
            row = 0 if k < 4 else 1 if k < 7 else 2 if k < 9 else 3
            col = (k, k - 4, k - 7, k - 9)[row]
            n = 4 - row
            balls(c, "bromomethane", x + (col - (n - 1) / 2) * 1.0, pan + 0.2 + 0.68 * row, 0.17, turn=0, tilt=20, heavy=heavy)
    c.text((x0 - half, 0.55), STRUT + "light")
    c.text((x0 + half, 0.4), STRUT + "heavy")
