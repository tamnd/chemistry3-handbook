"""T4, Chapter 8: a lump of rock, the ions in it, and its formula"""

from _t4_08 import apatite, CALCIUM, chem, FLUORIDE, GREY, math, page, panel, PHOSPHATE_INK, ROCK_INK, says, tint, words

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-08-three-views-apatite", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a grey-brown lump of rock with grains. What the particles do: a small piece of the crystal, violet calcium ions, brown phosphate groups with four pale oxygen atoms and green fluoride ions, close together. How we write it: Ca5(PO4)3F, five times two plus, three times three minus, one minus, sum zero.")
def f(c):
    page(c, FULL, H)
    for k, head in enumerate(("what you see", "what the particles do", "how we write it")):
        x = 0.2 + 4.45 * k
        panel(c, x, 0.7, x + 4.15, 6.0, GREY)
        words(c, x + 2.07, 6.35, head)
    pts = [(0.75, 1.9), (1.2, 1.35), (2.4, 1.2), (3.5, 1.5), (3.9, 2.5), (3.6, 3.7), (2.8, 4.4), (1.7, 4.3), (0.9, 3.4)]
    c.polygon(pts, fill=tint(ROCK_INK, 0.5), color="ink", width=1.2)
    for i in range(46):
        a, r = 2.4 * i, 1.25 * math.sqrt(i / 46)
        c.circle((2.35 + 1.1 * r * math.cos(a), 2.8 + r * math.sin(a)), 0.05 + 0.03 * (i % 4), fill=tint(ROCK_INK, (0.15, 0.7, 0.85)[i % 3]), color=None)
    words(c, 2.27, 5.3, "phosphate rock")
    apatite(c, 6.72, 3.35, 0.27, turn=-48, tilt=20)
    for y, ink, text in ((1.05, CALCIUM, "calcium"),):
        pass
    words(c, 6.72, 5.45, "apatite, one box")
    words(c, 11.17, 4.6, r"\large " + chem("Ca5(PO4)3F"))
    for y, a, b in ((3.6, "$5 \\times (2+)$", "$= 10+$"), (3.05, "$3 \\times (3-)$", "$= 9-$"), (2.5, "$1 \\times (1-)$", "$= 1-$")):
        words(c, 10.35, y, a)
        words(c, 12.1, y, b)
    c.segment((9.5, 2.15), (12.9, 2.15), color=GREY, width=0.8)
    words(c, 10.35, 1.8, "together")
    words(c, 12.1, 1.8, "$= 0$")
    says(c, 13.3, 0.35, "drawn")
