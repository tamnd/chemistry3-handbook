"""P10, Chapter 7, section 5. What a growing zircon takes in, and what it leaves out."""

from _p10_07 import CAPTURE, GREY, LEAD, LINE, page, says, words

from chb.figlib import BACK, FULL, MARK, figure, tint

H = 3.1
COLOURS = "real"
R = {"zirconium": 0.17, "uranium": 0.20, "lead": 0.27}


def ion(c, x, y, what):
    colour = {"zirconium": GREY, "uranium": CAPTURE, "lead": LEAD}[what]
    c.circle((x, y), R[what], fill="#ffffff" if what == "lead" else (tint(GREY, 0.45) if what == "zirconium" else CAPTURE), color=colour, width=1.8 if what == "lead" else 0.9, layer=MARK)


@figure("p10-07-zircon-takes-uranium", size=(FULL, H), kind="drawing",
        alt="A crystal with places in regular rows grows in an orange melt. Small grey ions of zirconium fill nearly all places, and two violet ions of uranium, a little larger, sit in the row as well. The much larger open ions of lead stay outside in the melt. On the right the three ions stand under each other with their names.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.1, 0.65, 9.4, 7.75, 0.3, color="#C2570C", width=1.2, fill="#F9D3AE", layer=BACK)
    c.path([(2.0, 1.5), (6.4, 1.5), (7.6, 3.95), (6.4, 6.4), (2.0, 6.4), (0.8, 3.95)], closed=True, color=LINE, width=1.4, fill="#EAF1F6")
    for j in range(8):
        y = 1.9 + 0.585 * j
        half = 3.4 - 0.49 * abs(y - 3.95) - 0.35
        n = int(2 * half / 0.6)
        for i in range(n + 1):
            ion(c, 4.2 - 0.3 * n + 0.6 * i, y, "uranium" if (j, i) in ((2, 6), (5, 2), (6, 7)) else "zirconium")
    for x, y in ((8.4, 6.7), (8.7, 4.6), (1.0, 6.9), (0.65, 1.7), (7.6, 1.35), (4.6, 7.1)):
        ion(c, x, y, "lead")
    for x, y in ((7.2, 6.9), (8.3, 2.8), (2.6, 7.1), (0.7, 5.5), (8.8, 5.7), (5.9, 1.05), (3.0, 1.02)):
        ion(c, x, y, "zirconium")
    ion(c, 8.0, 5.5, "uranium")
    c.arrow((7.75, 5.4), (7.05, 5.1), color=CAPTURE, width=1.4)
    for y, what, more in ((6.3, "zirconium", "at home here"), (4.4, "uranium", "a little larger, fits"), (2.5, "lead", "too large, stays out")):
        ion(c, 10.0, y, what)
        words(c, 10.4, y + 0.2, what, pos="right")
        words(c, 10.4, y - 0.22, more, pos="right", colour="mutedtext")
    says(c, 13.35, 0.25, "drawn, only one kind of place is shown")
