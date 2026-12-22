"""F1, Chapter 2, fig:lgs-prob-two-glasses. The two pairs of glasses of the problem, with the share of the light left open."""

from _f1_02 import GREEN

from chb.figlib import FULL, figure, tint

COLOURS = "real"
LIGHT, GREY = "#E8B93A", "#6E7780"


@figure("f1-02-prob-two-glasses", size=(FULL, 2.1), kind="apparatus",
        alt="Two beams of light from the left. The upper beam goes through a dark glass with the absorbance 2.0 and then through a lighter glass "
            "with 0.30. The lower beam goes through two dark glasses with 2.0 each. The shares behind the glasses are question marks.")
def prob_two_glasses(c):
    for y, second, shade in ((6.0, "0.30", 0.6), (1.6, "2.0", 0.15)):
        c.circle((1.0, y), 0.65, fill=tint(LIGHT, 0.3), width=1.0)
        for a, b, t in ((1.8, 7.0, 0.15), (7.9, 13.0, 0.88), (13.9, 19.0, 0.93)):
            c.polygon([(a, y - 0.8), (b, y - 0.8), (b, y + 0.8), (a, y + 0.8)], fill=tint(LIGHT, t), color="none", width=0)
        c.label((4.4, y), r"100\,\%", pos="center")
        c.text((10.4, y), "?", pos="center")
        c.text((16.4, y), "?", pos="center")
        for x, name, t in ((7.0, "2.0", 0.15), (13.0, second, shade)):
            c.polygon([(x, y - 1.2), (x + 0.9, y - 1.2), (x + 0.9, y + 1.2), (x, y + 1.2)], fill=tint(GREY, t), width=0.9)
            c.label((x + 0.45, y + 1.3), rf"A = {name}", pos="above", gap=2, color=GREEN)
