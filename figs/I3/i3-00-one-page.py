"""I3, front matter: three complexes counted in both ways, and five shapes with the number of their CO bands. fig:i3-one-page-of-counting."""

from _i3 import EDGE, GIFT, ce, page, panel, say, sheet
from _i3_octa import SHAPE, octa
from chb.figlib import FULL, figure, tint

THREE = (("Cr(CO)6", (("Cr, group 6", "6"), (r"6 CO", "12")), "18", "Cr(0), 6 d + 12"), ("CH3Mn(CO)5", (("Mn, group 7", "7"), (r"5 CO, 1 CH$_3$", "11")), "18", "Mn(I), 6 d + 12"),
         ("[Rh(CO)2I2]^-", (("Rh 9, 1 for the minus", "10"), ("2 CO, 2 I", "6")), "16", "Rh(I), 8 d + 8"))
FIVE = (("all six", "M(CO)6", "1"), ("one L", "M(CO)5L", "3"), ("trans", "M(CO)4L2", "1"), ("cis", "M(CO)4L2", "4"), ("fac", "M(CO)3L3", "2"))


@figure("i3-00-one-page-of-counting", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Upper row: three sheets of a count. Cr(CO)6: 6 and 12 are 18. CH3Mn(CO)5: 7 and 11 are 18. The ion with rhodium, two carbon monoxide and two iodines: 10 and 6 are 16. "
            "Under each stands the ionic count: 6 and 12, 6 and 12, 8 and 8. Lower row: five octahedra with the number of their infrared bands. All six carbon monoxide 1, five 3, four with "
            "the others opposite 1, four with the others side by side 4, three on one face 2.")
def one_page(c):
    page(c, FULL, 3.4)
    for k, (name, rows, total, ionic) in enumerate(THREE):
        x = 0.1 + 4.5 * k
        sheet(c, x, 8.45, ce(name), rows, w=4.26, h=0.58, total=total)
        say(c, x + 2.13, 5.62, ionic, size="small", color="mutedtext")
    panel(c, 0.1, 0.1, 13.36, 5.2, "")
    for k, (shape, body, bands) in enumerate(FIVE):
        p = (2.95 + 2.3 * k, 3.75)
        octa(c, p, 0.72, sides=SHAPE[shape], r=0.17, metal=0.18)
        say(c, p[0], 2.3, {"all six": "all six", "one L": "five"}.get(shape, rf"\textit{{{shape}}}"), size="small")
        say(c, p[0], 1.7, ce(body), size="small")
        c.rounded_rect(p[0] - 0.4, 0.35, p[0] + 0.4, 1.15, 0.1, color=None, fill=tint(GIFT, 0.86))
        say(c, p[0], 0.75, rf"\textbf{{{bands}}}")
    say(c, 0.3, 0.75, "bands of CO", pos="right", size="small")
    for y, fill, words in ((4.2, GIFT, "CO"), (3.55, "white", "L")):
        c.circle((0.5, y), 0.16, fill=fill, color=EDGE if fill == "white" else GIFT, width=1.2)
        say(c, 0.8, y, words, pos="right")
