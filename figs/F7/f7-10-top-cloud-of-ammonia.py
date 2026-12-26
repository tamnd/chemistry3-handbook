"""F7, Chapter 10, fig:cmb-top-cloud. The orbital 3a1 of ammonia, and the two dots of the drawing with lines."""

from _f7_10 import AMMONIA, DARK, frame, lobe, page, paint, s_cloud

from chb.figlib import WIDE, figure


@figure("f7-10-top-cloud-of-ammonia", size=(WIDE, 2.05), kind="orbital",
        alt="At the left ammonia in space with the orbital 3a1: a large plus part above the nitrogen atom, on the side without hydrogen atoms, a small minus part below it, and small minus clouds on the three hydrogen atoms. At the right the drawing with lines: N with three lines to H below and two dots above.")
def top(c):
    page(c, WIDE, 2.05)
    v = (24, 14, 1.4, (2.7, 2.35))
    clouds = lobe(c, v, (0, 0, 0), (0, 0, 1), 1.4, 1, 0.38) + lobe(c, v, (0, 0, 0), (0, 0, -1), 0.62, -1, 0.38, size="small")
    paint([*frame(c, v, AMMONIA), *clouds, *[q for p in AMMONIA[1:] for q in s_cloud(c, v, p, 0.26, -1, size="small")]])
    x, y = 8.2, 2.5
    for dx, dy in ((-1.0, -0.55), (0, -1.05), (1.0, -0.55)):
        f = 0.3 / (dx * dx + dy * dy) ** 0.5
        c.segment((x + f * dx, y + f * dy), (x + (1 - f * 0.8) * dx, y + (1 - f * 0.8) * dy), color=DARK, width=1.6)
        c.text((x + 1.12 * dx, y + 1.12 * dy), "H")
    c.text((x, y), "N")
    for s in (-1, 1):
        c.circle((x + 0.13 * s, y + 0.42), 0.06, fill=DARK, color=None)
    c.arrow((x - 1.6, y + 1.1), (x - 0.35, y + 0.5), color="muted", width=0.9)
    c.text((x - 1.7, y + 1.25), "the lone pair", pos="center", size="small", color="mutedtext")
