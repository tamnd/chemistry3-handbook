"""T1, Chapter 10, Section 3. One bucket at three levels: four times the height, twice the flow."""

from _t1_10 import FULL, GREY, OUT, WATER, figure, page, tank, tint, words

H = 2.5
CASES = ((1.25, "1.25 cm", "1.25 mL/s"), (5, "5 cm", "2.5 mL/s"), (20, "20 cm", "5 mL/s"))
FALL = 0.55                                   # how far below the hole the ground of the picture lies, in centimetres of the page


@figure("t1-10-leak-grows-with-level", size=(FULL, H), kind="drawing",
        alt="The same bucket three times, with a jet from a hole near its foot. With the water 1.25 centimetres above the hole 1.25 millilitres run out in a second and the jet falls short. With 5 centimetres it is 2.5 millilitres and the jet goes twice as far. With 20 centimetres it is 5 millilitres and the jet goes twice as far again.")
def way(c):
    page(c, FULL, H)
    for k, (h, name, flow) in enumerate(CASES):
        x = 0.5 + 4.45 * k
        up = 0.16 * h
        hole = 1.75
        tank(c, x, 1.5, x + 1.9, 5.3, hole - 1.5 + up)
        reach = 0.5 * (h / 1.25) ** 0.5       # the jet flies as far as the root of the level
        n = 24
        c.path([(x + 1.9 + reach * i / n, hole - 0.95 * (i / n) ** 2) for i in range(n + 1)], color=tint(WATER, 0.2), width=2.2)
        c.segment((x - 0.1, hole), (x + 1.9, hole), color="muted", width=0.6, dash="dashed")
        c.segment((x + 0.4, hole), (x + 0.4, hole + up), color=GREY, width=1.0, arrow="<->" if h > 1.25 else "")
        words(c, x + (0.5 if h > 1.25 else 0.95), hole + (up / 2 if h > 1.25 else 0.6), name, pos="right" if h > 1.25 else "center", colour=GREY)
        words(c, x + 1.4, 0.4, flow, colour=OUT)
        c.segment((x, 0.75), (x + 4.0, 0.75), color="muted", width=0.8)
