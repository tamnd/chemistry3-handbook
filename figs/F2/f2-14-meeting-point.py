"""F2, Chapter 14, fig:emg-meeting. A house from above with two ways out, a place to meet, eight names and seven people."""

from _f2_14 import BAD, CLOTH, GOOD, SMOKE, WAY, above, tint, words

from chb.figlib import FULL, figure

HERE = [(10.05, 3.2), (10.55, 3.45), (11.1, 3.3), (10.2, 2.65), (10.75, 2.75), (11.3, 2.7), (10.5, 2.15)]
assert len(HERE) == 7


@figure("f2-14-meeting-point", size=(FULL, 2.6), kind="drawing",
        alt="A house from above with four rooms and a corridor. Smoke is in one room. Dashed lines lead out through two doors to a tree on the right, where seven people stand. A list beside them has eight lines, seven ticks and one question mark.")
def meeting(c):
    c.view(0, 13.4, 0, 6.57)
    c.polygon([(0.3, 0.7), (7.3, 0.7), (7.3, 6.0), (0.3, 6.0)], fill="white", color="ink", width=2.4)
    for p, q in (((0.3, 4.0), (1.2, 4.0)), ((1.9, 4.0), (4.6, 4.0)), ((5.3, 4.0), (7.3, 4.0)), ((3.8, 4.0), (3.8, 6.0)), ((0.3, 2.7), (1.2, 2.7)), ((1.9, 2.7), (4.6, 2.7)), ((5.3, 2.7), (7.3, 2.7)), ((3.8, 0.7), (3.8, 2.7))):
        c.segment(p, q, width=1.4)
    c.polygon([(0.36, 4.06), (3.74, 4.06), (3.74, 5.94), (0.36, 5.94)], fill=tint(SMOKE, 0.55), color=None)
    words(c, 2.05, 5.0, "smoke")
    for y0, y1, x in ((3.0, 3.7, 7.3), (3.0, 3.7, 0.3)):
        c.segment((x, y0), (x, y1), color="white", width=4.0)
        c.segment((x, y0), (x, y1), color=GOOD, width=1.6)
    c.path([(4.95, 5.0), (4.95, 3.45), (9.5, 3.45)], color=WAY, width=1.4, dash="dashed", arrow="->")
    c.path([(4.95, 1.6), (4.95, 3.2), (9.5, 3.2)], color=WAY, width=1.4, dash="dashed", arrow="->")
    c.path([(1.55, 1.6), (1.55, 3.35), (0.05, 3.35), (0.05, 0.3), (9.0, 0.3), (10.1, 1.75)], color=WAY, width=1.4, dash="dashed", arrow="->")
    # the tree
    c.circle((10.6, 4.85), 0.95, fill=tint("#3F7D55", 0.45), color="#3F7D55", width=1.0)
    c.circle((10.6, 4.85), 0.16, fill="#8A6A2F", color=None)
    words(c, 10.6, 6.15, "place to meet", color=GOOD)
    for i, q in enumerate(HERE):
        above(c, *q, cloth=CLOTH[i % 4], r=0.15, turn=(0, 20, -15, 10, 0, -20, 5)[i])
    # the list
    c.polygon([(11.9, 1.0), (13.2, 1.0), (13.2, 5.2), (11.9, 5.2)], fill="white", width=1.0)
    for i in range(8):
        y = 4.85 - 0.5 * i
        c.segment((12.05, y), (12.6, y), width=1.0)
        if i != 5:
            c.path([(12.76, y + 0.02), (12.85, y - 0.1), (13.04, y + 0.16)], color=GOOD, width=1.6)
        else:
            c.text((12.9, y), r"\textbf{?}", color=BAD, gap=0)
    words(c, 11.55, 0.6, "seven of eight", color=BAD)
