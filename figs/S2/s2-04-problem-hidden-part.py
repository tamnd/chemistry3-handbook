"""S2, Chapter 4, fig:boa-problem-hidden-part. Three drawings of an iceberg, one is right."""

from _s2 import CM, INK, SKY, Art, box, dense, ground, page
from _s2_04 import BERG, SEA, berg

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-04-problem-hidden-part", size=(FULL, 2.1), kind="drawing",
        alt="Three drawings with the same white tip over the water. A: a thin part of ice is under the water. B: a part about three times as "
            "large as the tip is under the water. C: a part nine times as large as the tip is under the water.")
def problem_hidden_part(c):
    page(c, FULL, 2.1)
    a, h, w = Art(c), CM * 2.1 - 0.05, 4.286
    for k, deep in enumerate((0.09, 0.33, 1.0)):
        x = 0.05 + k * (w + 0.25)
        ground(c, x, 0.05, x + w, h, floor=3.3, wall=SKY, under=SEA)
        a.stroke([(x, 3.3), (x + w, 3.3)], "#4A9CC7", 2.0, soft=False)
        berg(Art(c, (x + w / 2, 3.3), 0.47), [(p, q if q > 0 else deep * q) for p, q in dense(BERG, 0.1)])
        a.c.path(box(x, 0.05, x + w, h, 0.3), closed=True, color="#C9B99C", width=1.2, layer=MAIN)
        c.text((x + 0.42, h - 0.45), rf"\textbf{{{'ABC'[k]}}}", size="LARGE", color=INK)
