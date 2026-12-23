"""Q1, Chapter 2, fig:box-three-views-dye. The second dye: the glass, the chain with its cloud, and eight electrons in the levels of a box of 1.11 nm."""

from _q1_02 import FULL, INK, KINETIC, SEEN, TOTAL, chain, glass, hard, level, light, math, text

from chb.figlib import figure
from chb.figlib.particles import three_views

COLOURS = "real"
H = 2.35


@figure("q1-02-three-views-dye", size=(FULL, H), kind="three-views", panels=3,
        alt="Three views of the second dye. What you see: a glass of a purple liquid in front of white light. What the particles do: a zigzag chain of five carbon atoms between two nitrogen atoms in one cloud. What the "
            "symbols say: a box with four full levels and an arrow to the fifth, 2.74 electronvolts computed.")
def views(see, do, symbols):
    three_views(see, do, symbols, height=9.0)
    glass(see, 5, 1.6, 4.4, 5.6, SEEN[1])
    for k, w in enumerate((450, 540, 640)):
        see.arrow((0.5, 5.9 - 0.9 * k), (2.4, 5.9 - 0.9 * k), color=light(w), width=1.6)
    for k, w in enumerate((450, 640)):
        see.arrow((7.6, 5.9 - 1.8 * k), (9.5, 5.9 - 1.8 * k), color=light(w), width=1.6)
    chain(do, 5, 5.2, 5, b=1.35, width=1.8)
    half = 4 * 1.35 * math.cos(math.radians(30))
    do.rounded_rect(5 - half, 4.0, 5 + half, 6.4, 1.1, color=None, fill="#DCE5FB", layer=0)
    text(do, 5, 2.6, "one cloud of 8 electrons", INK)
    x0, x1, y0 = 1.6, 6.6, 0.9
    hard(symbols, x0, x1, y0, 8.4, w=0.5)
    for j in range(1, 6):
        y = y0 + 0.93 * level(j, 8 * 0.139)
        symbols.segment((x0, y), (x1, y), color=TOTAL, width=1.3, dash="solid" if j < 5 else "dashed")
        if j < 5:
            for d in (-0.35, 0.35):
                symbols.circle((3.0 + d, y), 0.24, n=30, color=TOTAL, fill=TOTAL)
    a, b = (y0 + 0.93 * level(j, 8 * 0.139) for j in (4, 5))
    symbols.arrow((4.8, a), (4.8, b), color=KINETIC, width=1.4)
    gap = level(5, 8 * 0.139) - level(4, 8 * 0.139)
    assert f"{gap:.2f}" == "2.74"
    text(symbols, 7.3, (a + b) / 2, "2.74 eV", KINETIC, "right", gap=0)
