"""T3, Chapter 2, fig:hzx-problem-three-workshops. Three workshops that take grease off metal parts."""

from _t3 import ENERGY, GONE, LABEL, MARK, WATER, page, words
from _t3_02 import person, rect, room, specks, tub
from chb.figlib import FULL, figure


@figure("t3-02-problem-three-workshops", size=(FULL, 3.0), kind="drawing",
        alt="Three rooms. In room 1 a person with a mask stands beside an open tub, with many dots of vapour in the air. In room 2 "
            "a person stands beside a closed machine, with the dots inside it. In room 3 a person with gloves stands beside a sink "
            "of warm soapy water, with no dots in the air.")
def views(c):
    page(c, FULL, 3.0)
    for i, t in enumerate(("1  an open tub, a mask", "2  a closed machine", "3  warm soapy water")):
        x = 0.3 + 4.4 * i
        room(c, x, 1.2, x + 4.05, 6.6)
        words(c, x + 2.02, 0.65, t)
    person(c, 1.2, 1.25, 2.7, mask=True)
    tub(c, 3.05, 1.25, 1.9, 1.3, GONE)
    specks(c, 0.5, 2.8, 4.2, 6.4, 62, 3, r=0.06, keep=lambda x, y: x > 2.0 or y > 4.3)
    person(c, 5.6, 1.25, 2.7)
    c.rounded_rect(6.5, 1.25, 8.55, 3.9, 0.15, color="ink", width=1.8, fill="#FFFFFF")
    specks(c, 6.7, 1.9, 8.35, 3.7, 34, 5, r=0.06)
    rect(c, 6.68, 1.4, 8.37, 1.8, None, GONE, 0.65, 0)
    c.segment((7.2, 4.05), (7.85, 4.05), color="ink", width=2.4)
    person(c, 10.0, 1.25, 2.7)
    for s in (1, -1):
        c.circle((10.0 + s * 0.54, 1.25 + 0.45 * 2.7), 0.13, fill=ENERGY, color="ink", width=0.8, layer=LABEL)
    tub(c, 11.9, 1.25, 1.9, 1.3, WATER)
    for a, b, r in ((11.3, 2.25, 0.13), (11.6, 2.32, 0.17), (11.95, 2.25, 0.12), (12.25, 2.33, 0.16), (12.55, 2.25, 0.12)):
        c.circle((a, b), r, fill="#FFFFFF", color=WATER, width=0.8, layer=MARK)
