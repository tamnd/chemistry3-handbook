"""F2, Chapter 5, fig:mak-ten-turns. One turn of a closed flask, and a shake that does not reach the neck."""

import math

from _f2_05 import DEEP, PUSH, WATER, flask, on_its_head, outline_of, ring, stopper

from chb.figlib import FULL, figure


def bubble(c, p, r):
    """Air on its way up, flat below."""
    x, y = p
    c.path([(x + r * math.cos(math.radians(u)), y + r * math.sin(math.radians(u)) * (1 if u <= 180 else 0.35)) for u in range(0, 360, 12)],
           closed=True, fill="white", color=WATER, width=0.8)


@figure("f2-05-ten-turns", size=(FULL, 2.6), panels=4, kind="story",
        alt="Four pictures of a closed flask. Upright, with air in the neck above the ring. Turned over, and the air climbs through the neck as a bubble. Turned over, and the air "
            "has arrived under the floor of the flask. The last picture is a shake from side to side: the liquid in the neck stays where it is.")
def ten_turns(a, b, d, e):
    shape, mark = outline_of(100)
    r, top = shape[-1]
    for c in (a, b, d, e):
        c.view(-4.6, 4.6, -1.4, 14.2)
    flask(a, (0, 0), 100, fill=DEEP)
    stopper(a, (0, top), r=r)
    a.caption = "closed"
    on_its_head(b, (0, 0.2), bubble=False)
    for y, size in ((2.6, 0.42), (5.4, 0.45), (8.6, 0.9)):
        bubble(b, (0.1 if size < 0.6 else 0.5, y), size)
    b.arrow((3.6, 2.5), (3.6, 8.5), color=PUSH, width=1.2)
    b.caption = "it climbs"
    on_its_head(d, (0, 0.2))
    d.caption = "it has arrived"
    flask(e, (0, 0), 100, fill=DEEP)
    e.path(ring(shape, (0, 0), 5.8, mark), closed=True, color=None, fill="#DCE8F1")
    e.segment((-r, mark), (r, mark), color=WATER, width=0.8)
    stopper(e, (0, top), r=r)
    e.path([(-4.2, 9.2), (-1.7, 9.2)], arrow="<->", width=1.1)
    e.path([(1.7, 9.2), (4.2, 9.2)], arrow="<->", width=1.1)
    e.caption = "only a shake"
