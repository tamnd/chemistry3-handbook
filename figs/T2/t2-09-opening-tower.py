"""T2, Chapter 9, fig:dst-opening-tower. Towers of a real plant, and our own drawing of one tower with fifteen doors and a person."""

from _t2_09 import FULL, GREY, MARK, ROOT, math, page, person, shell, tint, words

from chb.figlib import figure, photo


@figure("t2-09-opening-tower", size=(FULL, 3.55), kind="photograph",
        alt="A photograph of steel towers with round doors, ladders and platforms. Beside it a drawing of one narrow tower with "
            "fifteen round doors, a ladder on its side and a small person at its foot.")
def views(c):
    page(c, FULL, 3.55)
    p = photo.show(c, photo.read(str(ROOT / "photos/distillation-columns")), 5.9, at=(0.35, 8.75), bar=False, credit=True)
    assert 8.75 - p.photo.height * p.k > 0.5
    x, y, w, h = 9.25, 0.95, 0.38, 7.1                                # 24 m are 7.1 cm, so a person of 1.75 m is 0.52 cm
    c.segment((7.0, 0.5), (13.0, 0.5), color="ink", width=1.4)
    c.polygon([(x - 0.12, 0.5), (x + w + 0.12, 0.5), (x + w, y), (x, y)], fill=tint(GREY, 0.6), color="ink", width=1.0)
    shell(c, x, y, w, h, fill=tint(GREY, 0.82))
    for i in range(15):
        v = y + 0.28 + i * (h - 0.55) / 14
        c.circle((x + w / 2, v), 0.12, fill="#FFFFFF", color="ink", width=1.0, layer=MARK)
        for k in range(6):
            t = math.pi * k / 3
            c.circle((x + w / 2 + 0.088 * math.cos(t), v + 0.088 * math.sin(t)), 0.012, fill="ink", color="ink", width=0.2, layer=MARK)
    a = x + w + 0.08
    for d in (0, 0.2):
        c.segment((a + d, 0.5), (a + d, y + h), color=GREY, width=0.8)
    for i in range(46):
        c.segment((a, 0.6 + 0.16 * i), (a + 0.2, 0.6 + 0.16 * i), color=GREY, width=0.6)
    for v in (3.24, 6.08):
        c.segment((x - 0.25, v), (x + w + 0.5, v), color="ink", width=1.2)
    person(c, 11.2, 0.5, 0.52)
    c.segment((8.2, 0.5), (8.2, 8.15), color=GREY, width=0.7)
    for v in (0.5, 8.15):
        c.segment((8.1, v), (8.3, v), color=GREY, width=0.7)
    words(c, 8.05, 4.4, ["about", "25 m"], pos="left")
    words(c, 10.35, 5.0, ["fifteen", "round doors"], pos="right")
    words(c, 10.35, 7.5, "a ladder", pos="right")
    words(c, 11.5, 0.8, "a person", pos="right")
