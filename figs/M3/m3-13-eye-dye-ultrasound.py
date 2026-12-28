"""M3, Chapter 13. Three ways to look for a crack with the half lengths of a standard."""

import math

from _m3 import CERAMIC, CRACK, FILL, GREY, LINE, MARK, METAL, page, panel, rect, says, soft, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-eye-dye-ultrasound", size=(FULL, 3.1), kind="drawing",
        alt="Three panels. The bare eye looks at a sheet: the table of the standard has no line for it. Dye: a red liquid has crept "
            "into a crack and shows as a line with a half length of 2.5 millimetres. A coil over the sheet feels electric currents, "
            "and the crack below it has a half length of 1.3 millimetres. The two cracks are drawn five times as long as they are.")
def views(c):
    page(c, FULL, 3.1)
    Z = 0.5
    for k, (t, u) in enumerate((("The bare eye", ["no line in", "the table"]), ("A liquid with colour", ["2.5 mm"]), ("A coil", ["1.3 mm"]))):
        x0 = 0.2 + 4.42 * k
        x = x0 + 2.11
        panel(c, x0, 0.75, x0 + 4.22, 7.6, t)
        rect(c, x - 1.75, 2.35, x + 1.75, 4.55, colour=METAL, width=1.0, fill=tint(METAL, 0.78), layer=FILL)
        words(c, x, 1.5, u, colour=CRACK if k else "ink")
        if k == 0:
            c.path(soft([(x - 0.85, 5.75), (x, 6.3), (x + 0.85, 5.75), (x, 5.25)], closed=True), closed=True, color=LINE, width=1.4, fill="#ffffff")
            c.circle((x, 5.77), 0.27, fill=METAL, color=LINE, width=1.0)
            words(c, x, 3.45, "a crack?")
            for s in (-1, 1):
                c.segment((x + 0.25 * s, 5.2), (x + 1.0 * s, 4.6), color=GREY, width=0.9, dash="dotted")
        else:
            a = Z * (2.54 if k == 1 else 1.27)
            if k == 1:
                c.path(soft([(x - a, 3.7), (x - a / 2, 3.76), (x, 3.68), (x + a / 2, 3.75), (x + a, 3.7)]), color=tint(CRACK, 0.6), width=7)
            c.path(soft([(x - a, 3.7), (x - a / 2, 3.76), (x, 3.68), (x + a / 2, 3.75), (x + a, 3.7)]), color=CRACK, width=1.6, layer=MARK)
            for v in (x, x + a):
                c.segment((v, 2.85), (v, 3.1), color=LINE, width=1.0, layer=MARK)
            c.segment((x, 2.97), (x + a, 2.97), color=LINE, width=1.0, layer=MARK)
            if k == 1:
                c.path(soft([(x, 6.35), (x + 0.32, 5.75), (x, 5.42), (x - 0.32, 5.75)], closed=True, times=2), closed=True, color=CRACK, width=1.2, fill=tint(CRACK, 0.5))
            else:
                for j in range(4):
                    c.path([(x + 0.75 * math.cos(math.radians(d)), 5.25 + 0.27 * j + 0.17 * math.sin(math.radians(d))) for d in range(0, 361, 10)], color=CERAMIC, width=1.7)
                c.path([(x + 0.75, 5.25), (x + 1.35, 5.25)], color=CERAMIC, width=1.7)
                c.path([(x + 0.75, 6.06), (x + 1.35, 6.06)], color=CERAMIC, width=1.7)
    says(c, 13.2, 0.35, "drawn; the cracks five times as long")
