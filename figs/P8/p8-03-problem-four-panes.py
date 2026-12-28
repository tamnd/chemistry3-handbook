from _p8_03 import EDGE, GLASS, METAL, STRUT, WATER, area, box, cos, page, sin

from chb.figlib import FILL, FULL, MAIN, figure

COLOURS = "real"


@figure("p8-03-problem-four-panes", size=(FULL, 2.55), kind="drawing",
        alt="Four vertical panes with one drop each, from the side. A is 3 millimetres wide, 4 cubic millimetres, 80 degrees below and 50 "
            "above. B is 8 wide, 44 cubic millimetres, 60 and 30. C is 4 wide, 25 cubic millimetres, 110 and 100. D is 7 wide, 18 cubic "
            "millimetres, 50 and 10.")
def panes(c):
    page(c, FULL, 2.55)
    s, mid = 0.36, 4.2
    for i, (name, w, v, lo, up) in enumerate((("A", 3, 4, 80, 50), ("B", 8, 44, 60, 30), ("C", 4, 25, 110, 100), ("D", 7, 18, 50, 10))):
        x = 0.95 + i * 3.4
        box(c, x - 0.3, 2.3, x, 6.1, GLASS, 0.6)
        c.segment((x, 2.3), (x, 6.1), color=METAL, width=1.3)
        h, top = w * s, mid + w * s / 2
        a, b = {"A": (0.42, 0.45), "B": (0.5, 0.5), "C": (0.95, 0.95), "D": (0.55, 0.42)}[name]
        p = ((0, 0), (a * h * sin(up), a * h * cos(up)), (b * h * sin(lo), h - b * h * cos(lo)), (0, h))
        pts = []
        for k in range(41):
            t = k / 40
            q = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
            pts.append((x + sum(m * n[0] for m, n in zip(q, p, strict=True)), top - sum(m * n[1] for m, n in zip(q, p, strict=True))))
        area(c, pts, WATER, 0.65, FILL)
        c.path(pts, color=EDGE, width=1.5, layer=MAIN)
        c.text((x + 2.0, 5.75), rf"\strut\textbf{{{name}}}")
        c.text((x + 1.0, 1.85), STRUT + f"{w} mm, {v} mm³")
        c.text((x + 1.0, 1.35), STRUT + f"above {up}°")
        c.text((x + 1.0, 0.85), STRUT + f"below {lo}°")
