"""S14, Chapter 3, fig:brg-three-views. A cube of salt: what you see, what the ions do, what the symbols say."""

from _s14_03 import RAY, STRUT, View, along, cube, layer, page, tint

from chb.figlib import FULL, figure

A = 28.0


@figure("s14-03-three-views-crystal-and-spots", size=(FULL, 2.3), kind="three-views",
        alt="Three panels. What you see: a clear cube of salt on a table. What the particles do: a ray is reflected by three layers of ions, at one angle. What the symbols say: n lambda equals 2 d sine theta, with d equal to 282 picometres.")
def three_views(c):
    page(c, FULL, 2.3)
    for k, words in enumerate(("what you see", "what the particles do", "what the symbols say")):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 0.75, x + 4.25, 5.6, 0.12, color="muted", width=0.8)
        c.text((x + 2.12, 0.35), STRUT + words)
    v = View(2.27, 3.1, 1.75, az=28, el=20)
    c.path([(0.35, 1.0), (4.2, 1.0), (4.2, 2.55), (0.35, 2.55)], closed=True, color=None, fill=tint("#8B6B4A", 0.75))
    cube(c, v, (-0.5, -0.5, -0.5), (0.5, 0.5, 0.5), colour="#64748B", fill=tint("#93A8C4", 0.72), hidden=False)
    for i in (0.25, 0.6):
        c.segment(v((0.5 - 1.0 * i, -0.5, 0.3)), v((0.35 - 1.0 * i, -0.5, 0.05)), color="white", width=1.4)
    x = 4.6
    for j, y in enumerate((3.0, 2.2, 1.4)):
        layer(c, x + 0.3, x + 3.95, y, step=0.456, r=(0.1, 0.15), first=j % 2 == 0)
    p = (x + 2.12, 3.0)
    q = (x + 2.12, 2.2)
    for h, far in ((p, 2.05), (q, 2.05)):
        c.segment(along(h, 180 - A, far), h, color=RAY, width=1.4)
        c.arrow(h, along(h, A, far), color=RAY, width=1.4)
    c.angle(p, along(p, 0, 1), along(p, A, 1), r=34, label=r"\theta")
    c.text((x + 2.12, 4.95), STRUT + "in step", color=RAY)
    x = 9.05
    c.label((x + 2.12, 4.1), r"n\lambda = 2d\sin\theta", pos="center", size="Large")
    c.label((x + 2.12, 2.8), r"d = 282\ \mathrm{pm}", pos="center", size="large")
    c.label((x + 2.12, 1.85), r"\mathrm{NaCl}", pos="center", size="large")
