"""P3, Chapter 4, fig:one-four-strokes. The best round as four strokes of a piston."""

from _p3_04 import BIG, COLD, GREY, HEAT, TC, TH, V1, V2, V3, V4, bath, cylinder, flow, page, say

from chb.figlib import FULL, figure

H = 3.0
UNIT = 3.5 / V3                                                        # cm for one litre
STROKES = ((V1, V2, TH, "hot", "1"), (V2, V3, TC, "", "2"), (V3, V4, TC, "cold", "3"), (V4, V1, TH, "", "4"))
assert [round(v) for v in (V1, V2, V3, V4)] == [10, 20, 72, 36]


@figure("p3-04-four-strokes", size=(FULL, H), kind="apparatus",
        alt="Four cylinders. 1: on the hot bath the gas expands from 10 to 20 litres at 500 kelvin. 2: in a sleeve it expands to 72 litres and cools to 300 kelvin. 3: on "
            "the cold bath it is pressed to 36 litres at 300 kelvin. 4: in the sleeve it is pressed to 10 litres and warms to 500 kelvin.")
def strokes(c):
    page(c, FULL, H)
    step, w, y = BIG / 4, 1.5, 2.35
    for k, (va, vb, t, where, name) in enumerate(STROKES):
        x = (k + 0.5) * step
        hot = t == TH
        cylinder(c, x, y, w, 3.95, vb * UNIT, gas=HEAT if hot else COLD, k=0.75 if hot else 0.8, sleeve=not where)
        a, b = y + va * UNIT + 0.08, y + vb * UNIT + 0.08
        c.segment((x - w / 2 + 0.05, a), (x + w / 2 - 0.05, a), color=GREY, width=0.9, dash="dashed")
        if abs(b - a) > 0.6:
            s = 0.2 if b > a else -0.2
            c.arrow((x + 0.4, a + s * 0.4), (x + 0.4, b - s * 1.4), width=1.6)
        else:
            c.arrow((x + 0.4, a + 0.03), (x + 0.4, b + 0.75), width=1.6)
        if where:
            bath(c, x - 0.95, x + 0.95, 1.1, f"{TH if hot else TC:.0f} K", hot, 0.6)
            low, up = (x - 0.4, 1.42), (x - 0.4, y - 0.02)
            flow(c, *((low, up) if hot else (up, low)), 1, 1, HEAT, 0.15)
            say(c, x - 0.12, 1.88, "heat", HEAT, "right")
        else:
            say(c, x, 1.1, "sleeve, no heat", "mutedtext")
        say(c, x, 6.95, f"{name}", size="normalsize")
        say(c, x, 0.4, f"end: ${t:.0f}$ K, ${vb:.0f}$ L", size="footnotesize")
