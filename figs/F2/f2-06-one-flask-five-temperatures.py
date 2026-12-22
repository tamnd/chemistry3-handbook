"""F2, Chapter 6, fig:bat-one-flask-five-temperatures. A flask on a bare plate, with five places and what one can say about each."""

from _f2_06 import HOT, bar, heat, layered, plate, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
WATT, THICK, LAMBDA, AREA = 300.0, 0.0020, 1.2, 0.0050
STEP = WATT * THICK / (LAMBDA * AREA)
assert round(STEP) == 100


@figure("f2-06-one-flask-five-temperatures", size=(FULL, 2.75), kind="drawing",
        alt="A round flask with water stands on a glowing plate. Five places are marked. The surface of the plate: hotter than all the rest. The glass "
            "outside: above 180 °C. The glass inside: a little above 80 °C. The middle of the water: 80 °C. The neck: cooler.")
def five(c):
    c.view(-17, 17, -3.0, 14.4)
    plate(c, 0, 0, w=15, h=2.7, glow=True)
    p = ch.glass.round_flask(c, (0, 0), 500, liquid=0, neck=4.0)
    layered(c, p.outline, (0, 0), ch.glass.level(p.outline, 250), lambda z: heat(0.42 + 0.5 * max(0.0, 1 - z / 0.12)))
    for s in (-1, 1):
        c.path([(s * a, b) for a, b in p.outline], width=1.8)
    bar(c, (0, 0.75), w=2.6)
    marks = (("5", (0.0, 11.6), (8.0, 12.2), "the neck: cooler"),
             ("4", (1.2, 3.6), (8.0, 8.4), "the middle: 80 °C"),
             ("3", (1.3, 0.42), (8.0, 4.6), "glass inside: a little above 80 °C"),
             ("2", (-1.4, 0.05), (-8.0, 4.6), f"glass outside: above {80 + STEP:.0f} °C"),
             ("1", (-4.6, 0.0), (-8.6, 1.6), "the plate: hotter still"))
    for n, p, q, words in marks:
        left = q[0] < 0
        c.segment(p, (q[0] - (-0.6 if left else 0.6), q[1]), width=0.7)
        c.circle(p, 0.2, fill=HOT if n in "12" else "ink", color=None)
        c.circle(q, 0.62, fill=tint(HOT, 0.8) if n in "12" else "white", width=0.8)
        c.text(q, n, gap=0, size="small")
        if left:
            c.text((q[0] + 0.7, q[1] + 1.15), words, pos="left", gap=0, size="small")
        else:
            c.text((q[0] - 0.7, q[1] + 1.15), words, pos="right", gap=0, size="small")
