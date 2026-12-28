"""E3, Chapter 4, fig:egg-net-with-pores. Two nets that cover the same area: thin threads with narrow gaps, thick threads with wide gaps."""

from _e3_04 import BACK, FULL, GREY, PALE, PROTEIN, figure, mask, net, page, words

THIN, TIMES = 0.42, 3.4                              # the side of a gap on the left in cm, and how much wider everything is on the right


@figure("e3-04-net-with-pores", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Two square boxes of pale blue water, each with a red net. The left net has many thin threads and narrow gaps. The right "
            "net has few thick threads and gaps more than three times as wide. The red covers the same share of both boxes.")
def pores(c):
    page(c, FULL, 2.7)
    boxes = ((0.2, 0.75, 6.4, 6.0), (7.0, 0.75, 13.2, 6.0))
    red = []
    for k, (box, side, wide) in enumerate(zip(boxes, (THIN, THIN * TIMES), (1.7, 1.7 * TIMES), strict=True)):
        x0, y0, x1, y1 = box
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=PALE, layer=BACK)
        red.append(net(c, box, side, wide, PROTEIN, seed=(4, 9)[k], jitter=0.2) * wide)
        mask(c, box)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=GREY, width=1.2)
        words(c, (x0 + x1) / 2, 6.4, ("thin threads, narrow gaps", "thick threads, wide gaps")[k])
    assert abs(red[1] / red[0] - 1) < 0.08, red
    words(c, 6.7, 0.3, "the same amount of protein, and water in all gaps", color="mutedtext")
