"""T1, Chapter 10, Section 6. The bottle with its four holes, in a basin in the sink, under a thin stream."""

from _t1_10 import FULL, GREY, METAL, WATER, figure, page, stream, tap, tint, words

H = 3.5


@figure("t1-10-lab-leaking-bottle", size=(FULL, H), kind="apparatus",
        alt="A clear plastic bottle without its cap stands upright in a low basin, and the basin stands in a sink with an open drain. A thin stream from the tap runs into the neck. The water in the bottle stands at the mark 7. A strip of tape on the side has marks from 0 at the holes up to 20 centimetres. Thin jets leave the holes near the foot and fall into the basin.")
def way(c):
    page(c, FULL, H)
    c.path([(1.6, 3.2), (2.0, 3.2), (2.3, 0.7), (6.1, 0.7), (6.1, 0.2)], width=2.0, color=METAL)
    c.path([(11.9, 3.2), (11.5, 3.2), (11.2, 0.7), (6.9, 0.7), (6.9, 0.2)], width=2.0, color=METAL)
    c.path([(3.9, 1.65), (4.15, 0.85), (8.85, 0.85), (9.1, 1.65)], width=1.3)
    x0, x1, y0, y1 = 5.7, 7.3, 0.95, 6.1                                  # the straight part of the bottle; 0.21 cm for one centimetre
    hole, one = y0 + 0.63, 0.2
    level = hole + 7.5 * one
    c.path([(x0, y0), (x1, y0), (x1, level), (x0, level)], closed=True, color=None, fill=tint(WATER, 0.72))
    c.segment((x0, level), (x1, level), color=WATER, width=1.1)
    c.path([(6.25, 7.15), (6.25, 6.75), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (6.75, 6.75), (6.75, 7.15)], width=1.3)
    stream(c, 6.5, level, 7.7, 0.08)
    tap(c, 6.5, 7.7, 0.3)
    for d, x in ((-1, x0), (1, x1)):
        c.path([(x + d * 0.8 * i / 20, hole - 0.6 * (i / 20) ** 2) for i in range(21)], color=tint(WATER, 0.2), width=1.3)
    for d in (-0.35, 0.35):
        c.circle((6.5 + d, hole), 0.045, width=0.8, fill="ink")
    c.path([(6.95, hole - 0.05), (7.2, hole - 0.05), (7.2, hole + 20.6 * one), (6.95, hole + 20.6 * one)], closed=True, width=0.7, fill="white")
    for k in range(21):
        c.segment((6.95, hole + k * one), (6.95 + (0.25 if k % 5 == 0 else 0.13), hole + k * one), width=0.8)
    for k in (0, 5, 10, 15, 20):
        words(c, 7.4, hole + k * one, str(k), pos="right")
    words(c, 9.3, hole + 20 * one, "cm above the holes", colour=GREY)
    for x, y, t, p in ((3.9, 6.6, "a thin stream", (6.4, 7.35)), (3.9, 5.2, "no cap", (6.2, 7.0)), (3.9, 3.95, "here it rests", (5.65, level)), (3.9, 2.3, "the holes", (5.6, hole + 0.02))):
        words(c, x, y, t, pos="left", colour=GREY)
        c.segment((x + 0.1, y), p, color="muted", width=0.6)
    words(c, 9.35, 2.3, "basin", pos="right", colour=GREY)
    c.segment((9.3, 2.2), (9.05, 1.6), color="muted", width=0.6)
    words(c, 12.0, 2.3, "sink", pos="right", colour=GREY)
    words(c, 7.2, 0.3, "the drain is open", pos="right", colour=GREY)
