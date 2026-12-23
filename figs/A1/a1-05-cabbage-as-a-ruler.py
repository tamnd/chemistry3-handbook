"""A1, Chapter 5, fig:abt-cabbage. The colours of cabbage juice against the pH, over the windows of three dyes."""

from _a1_05 import STRUT, WINDOWS, cabbage, page

from chb.figlib import FULL, figure
from chb.figlib import physics as phy

COLOURS = "real"
SHADES = {"methyl red": ("#D7263D", "#E9C46A"), "bromothymol blue": ("#E8C93A", "#2F6DB5"), "phenolphthalein": ("#F6F3F6", "#D63384")}


@figure("a1-05-cabbage-as-a-ruler", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A band of colours over the pH from 1 to 13: red, pink, violet, blue, green and yellow for cabbage juice. Under it three shorter bands: methyl red changes from red to yellow between 4.2 and "
            "6.2, bromothymol blue from yellow to blue between 6.0 and 7.6, phenolphthalein from colourless to pink between 8.2 and 9.8.")
def ruler(c):
    page(c, FULL, 2.35)
    f = phy.Frame(c, (1, 13), (0, 4), box=(3.4, 1.15, 13.0, 5.6))
    n = 96
    for i in range(n):
        a = 1 + 12 * i / n
        x, y = cabbage(a + 6 / n), 2.95
        c.polygon([f(a, y), f(min(13, a + 12.6 / n), y), f(min(13, a + 12.6 / n), 3.9), f(a, 3.9)], fill=x, color=None)
    c.text((3.2, f(1, 3.42)[1]), STRUT + "red cabbage", pos="left", gap=0)
    for k, (name, (one, two)) in enumerate(SHADES.items()):
        a, b = WINDOWS[name]
        y = 2.05 - 0.8 * k
        for x0, x1, colour in ((1, a, one), (b, 13, two)):
            c.polygon([f(x0, y), f(x1, y), f(x1, y + 0.55), f(x0, y + 0.55)], fill=colour, color="#9AA3AF", width=0.5)
        m = 24
        for i in range(m):
            t = (i + 0.5) / m
            mix = "#" + "".join(f"{round((1 - t) * int(one[j:j + 2], 16) + t * int(two[j:j + 2], 16)):02X}" for j in (1, 3, 5))
            u, v = a + (b - a) * i / m, min(b, a + (b - a) * (i + 1.1) / m)
            c.polygon([f(u, y), f(v, y), f(v, y + 0.55), f(u, y + 0.55)], fill=mix, color=None)
        for v in (a, b):
            c.segment(f(v, y), f(v, y + 0.55), width=1.1)
        c.text((3.2, f(1, y + 0.27)[1]), STRUT + name, pos="left", gap=0)
    f.axes("", "", "", "", xticks=range(1, 14), yticks=[], over=0.2)
    c.text((8.2, 0.43), STRUT + "pH", color="mutedtext")
