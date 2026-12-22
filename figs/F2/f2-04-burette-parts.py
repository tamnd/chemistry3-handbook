"""F2, Chapter 4, fig:wei-burette-parts. A burette of 50 mL in its stand, and a piece of its scale enlarged."""

from _f2_04 import WATER
from _f2_04_glass import tube

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

READING = 12.47
K = 17.4                 # the length of 1 mL on the enlarged scale; the tube is drawn 11.5 wide, and in real glass 1 mL is 9.6 long


def note(c, p, q, words, pos="right"):
    c.path([p, q], color="muted", width=0.5)
    c.text(q, words, pos=pos, gap=2)


@figure("f2-04-burette-parts", size=(FULL, 3.5), panels=2, cols=2, kind="apparatus",
        alt="A: a burette of 50 millilitres in a stand, over a conical flask on a white sheet. Zero is at the top and 50 at the bottom. Lines name the "
            "clamp, the tap and the tip. B: the scale enlarged from 12 to 13. The numbers grow downward, and the lowest point of the water stands at 12.47.")
def burette_parts(a, b):
    a.view(-19, 25, -1.5, 63)
    ch.glass.stand(a, -8, 0, 60, clamps=[(-0.9, 44)], width=15, foot=3)
    a.polygon([(-5, 0), (5, 0), (5, 0.35), (-5, 0.35)], fill="white", width=0.7)
    ch.glass.conical_flask(a, (0, 0.35), capacity=100, liquid=30, colour=WATER)
    p = ch.glass.burette(a, (0, 11.2), capacity=50, reading=READING, length=42, marks=[0, 10, 20, 30, 40, 50], colour=WATER)
    note(a, (1.0, 58), (5, 58), "filled above the zero")
    note(a, (0.8, 11.2 + p.level), (5, 11.2 + p.level), "level of the liquid")
    note(a, (-0.9, 44), (-9.5, 48), "clamp", "left")
    note(a, (1.6, 13.95), (5, 15.5), "tap")
    note(a, (0.3, 11.6), (5, 10.6), "tip")
    note(a, (4.6, 0.4), (7.5, 2.2), "white sheet")
    a.caption = "a burette for 50 mL"
    b.view(-11.5, 16, -1, 24)
    r = 5.75                                        
    y = 20.5 - K * (READING - 12)
    tube(b, 0, r, -0.6, 23.5, level=y, rise=2.2, colour=WATER)
    for i in range(-1, 12):
        h = 20.5 - K * i / 10
        n = 6.2 if i in (0, 10) else 3.2
        b.segment((-r, h), (-r + n, h), width=1.0 if i in (0, 10) else 0.7)
        if i in (0, 5, 10):
            b.text((-r, h), {0: "12", 5: "12.5", 10: "13"}[i], pos="left", gap=4)
    b.path([(9, y), (0.5, y)], color=WATER, width=0.7, dash="dashed")
    b.text((9, y), "12.47", pos="right", color=WATER, gap=2)
    b.path([(8, 21.5), (8, 16)], width=1.0, arrow="->")
    b.text((8.4, 18.8), "numbers grow", pos="right", gap=2)
    b.caption = "a piece of its scale"
