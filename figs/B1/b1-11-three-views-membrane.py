"""B1, Chapter 11, fig:lip-three-views. The skin of a cell as a line in a microscope, as a sheet of two layers and as one molecule."""

from _b1 import outline, page
from _b1_11 import GREY, SEA, TAIL, Phospholipid, say, sheet, tint, upright
from chb.figlib import FULL, figure

H = 3.0


@figure("b1-11-three-views-membrane", size=(FULL, H), kind="three-views",
        alt="Three panels. Left, for the eye: the round field of a microscope with two cells, each with a thin line around it and a darker nucleus, and a bar of 10 micrometres. Middle, the molecules: a sheet of two layers of signs with heads outside and tails inside, water above and below, 4 nanometres thick. Right, the formula: one phospholipid that stands upright, with its head at the top and two tails, one of them bent.")
def f(c):
    page(c, FULL, H)
    for x, name in ((2.05, "the eye"), (6.45, "the molecules"), (11.1, "the formula")):
        say(c, x, 7.2, name)
    for x in (4.15, 8.85):
        c.segment((x, 0.35), (x, 6.95), color="light", width=0.8)
    c.circle((2.05, 4.15), 1.85, color=GREY, width=1.2, fill="#F8FAFC")
    for x, y, r, s in ((1.4, 4.75, 0.7, 3), (2.75, 4.15, 0.76, 8)):
        c.polygon(outline(x, y, r, s, 0.08), color="#334155", width=1.0, fill="#E8EEF4")
        c.circle((x + 0.1, y - 0.05), 0.27, color=None, fill="#B8C4D2")
    c.segment((1.6, 2.72), (2.5, 2.72), color="ink", width=1.2)
    say(c, 2.05, 2.99, "10 µm")
    say(c, 2.05, 1.6, "a line", GREY)
    say(c, 2.05, 1.05, "through a microscope", GREY)
    c.polygon([(4.45, 1.9), (8.0, 1.9), (8.0, 6.35), (4.45, 6.35)], color=None, fill=SEA)
    c.polygon([(4.45, 2.75), (8.0, 2.75), (8.0, 5.5), (4.45, 5.5)], color=None, fill=tint(TAIL, 0.88))
    sheet(c, 4.66, 7.8, 4.12, half=1.38, step=0.39)
    say(c, 6.2, 6.05, "water", GREY)
    say(c, 6.2, 2.2, "water", GREY)
    upright(c, 8.17, 2.57, 3.1, "", "right")
    say(c, 6.25, 1.35, "a sheet of two layers", GREY)
    say(c, 6.25, 0.8, "4 nm thick", GREY)
    m = Phospholipid(c, (10.95, 4.85), b=0.235, turn=-90, letters=False, width=1.1)
    say(c, 11.75, m.p[1], "head", "#4D7C0F", "right")
    say(c, 12.2, 2.6, "tails", TAIL, "right")
