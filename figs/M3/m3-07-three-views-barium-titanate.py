"""M3, Chapter 7, fig:fie-three-views. A ceramic capacitor for the eye, the cell with its shifted ion, and the symbols."""

from _m3_07 import *

COLOURS = "real"
BA, TI, OX, BROWN, TIN, RICE = "#8FC48F", "#E2E8F0", "#C30503", "#A9825A", "#C9CDD3", "#F3EBD8"


@figure("m3-07-three-views-barium-titanate", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three pictures. For the eye: a small brown chip with two ends of bright metal beside a grain of rice, which is four times as long. The ions: a square cell with barium at the corners, oxide in the middle of the sides "
            "and titanium a little above the middle. On paper: the formula, one barium 2+, one titanium 4+, three oxide 2-, and a permittivity from 1200 to 10,000.")
def views(c):
    page(c, FULL, 2.7)
    for x in (4.35, 8.85):
        c.segment((x, 0.35), (x, 6.5), color="muted", width=0.6)
    for x, w in ((2.2, "for the eye"), (6.6, "the ions"), (11.1, "on paper")):
        words(c, x, 6.25, w)
    s = 0.55                                                       # cm for a millimetre; the chip is 1.6 mm by 0.8 mm, the grain 6.5 mm by 2 mm
    n = 48
    grain = [(2.2 + 3.25 * s * math.cos(2 * math.pi * k / n), 2.9 + 1.0 * s * math.sin(2 * math.pi * k / n) * (1 - 0.12 * math.cos(2 * math.pi * k / n))) for k in range(n)]
    c.path(grain, closed=True, color="#8C7B5A", width=1.0, fill=RICE, layer=FILL)
    x, y = 2.2, 4.7
    rect(c, x - 0.8 * s, y - 0.4 * s, x + 0.8 * s, y + 0.4 * s, colour=LINE, width=0.8, fill=BROWN, layer=FILL)
    for sg in (1, -1):
        rect(c, x + sg * 0.8 * s - (0.3 * s if sg > 0 else 0), y - 0.4 * s, x + sg * 0.8 * s + (0 if sg > 0 else 0.3 * s), y + 0.4 * s, colour=LINE, width=0.8, fill=TIN, layer=MARK)
    words(c, 2.2, 5.3, "a chip")
    words(c, 2.2, 1.95, "a grain of rice")
    c.segment((2.2 - 0.5 * s, 1.2), (2.2 + 0.5 * s, 1.2), color=LINE, width=1.6)
    words(c, 2.2, 0.85, "1 mm")
    x0, y0, a = 5.25, 2.3, 2.7
    rect(c, x0, y0, x0 + a, y0 + a, colour=GREY, width=0.9)
    for p in ((0, 0), (1, 0), (0, 1), (1, 1)):
        c.circle((x0 + a * p[0], y0 + a * p[1]), 0.32, fill=BA, color=LINE, width=0.9, layer=MARK)
    for p in ((0.5, 0), (0.5, 1), (0, 0.5), (1, 0.5)):
        c.circle((x0 + a * p[0], y0 + a * p[1]), 0.25, fill=OX, color=LINE, width=0.9, layer=MARK)
    mid = (x0 + a / 2, y0 + a / 2)
    c.circle(mid, 0.2, color="muted", width=0.9, dash="dashed", layer=MARK)
    c.circle((mid[0], mid[1] + 4 * 13.7 / 401.8 * a), 0.2, fill=TI, color=LINE, width=0.9, layer=LABEL)
    words(c, 6.6, 1.35, "one ion beside the middle")
    words(c, 6.6, 0.85, "shift four times too large", colour="mutedtext")
    words(c, 11.1, 5.2, r"$\mathrm{BaTiO_3}$")
    for k, (col, r, w) in enumerate(((BA, 0.24, "one barium 2+"), (TI, 0.17, "one titanium 4+"), (OX, 0.2, "three oxide 2−"))):
        yy = 4.35 - 0.6 * k
        c.circle((9.75, yy), r, fill=col, color=LINE, width=0.9, layer=MARK)
        words(c, 10.15, yy, w, pos="right", gap=0)
    words(c, 11.1, 2.2, "relative permittivity")
    words(c, 11.1, 1.7, "1200 to 10,000")
