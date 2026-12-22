"""F1, Chapter 2, fig:lgs-emanation-setup. The experiment of 1900 after the words of the paper: a drawing without a scale."""

from _f1_02 import BLUE, RED

from chb.figlib import FULL, figure, tint

METAL, PAPER, POWDER = "#B9BEC4", "#F1E3C2", "#D9D4C8"
COLOURS = "real"


@figure("f1-02-emanation-setup", size=(FULL, 2.35), kind="apparatus",
        alt="From left to right: an arrow for the stream of air, a plug of cotton wool, a long metal tube with a paper box of thorium oxide in it, and "
            "a wider metal cylinder with small holes at its end and a rod in the middle. A battery of 100 volts is joined to the cylinder, and an "
            "electrometer to the rod. Red dots of the gas come out of the paper box and fill the cylinder.")
def emanation_setup(c):
    y = 5.4
    c.polygon([(1.4, y - 0.8), (12.2, y - 0.8), (12.2, y + 0.8), (1.4, y + 0.8)], fill=tint(METAL, 0.75), color=None, width=0)
    c.polygon([(12.2, y - 1.9), (19.6, y - 1.9), (19.6, y + 1.9), (12.2, y + 1.9)], fill=tint(METAL, 0.75), color=None, width=0)
    for s in (-1, 1):                                                       # the walls
        c.path([(1.4, y + 0.8 * s), (12.2, y + 0.8 * s), (12.2, y + 1.9 * s), (19.6, y + 1.9 * s)], color="ink", width=1.5)
    for a, b in ((-1.9, -1.45), (-1.05, -0.6), (-0.2, 0.2), (0.6, 1.05), (1.45, 1.9)):
        c.segment((19.6, y + a), (19.6, y + b), color="ink", width=1.5)
    # the cotton wool
    c.rounded_rect(2.1, y - 0.72, 3.5, y + 0.72, 0.3, fill="white", color="ink", width=0.8)
    for i in range(4):
        c.curve([(2.3, y - 0.45 + 0.3 * i), (2.6, y - 0.3 + 0.3 * i), (2.95, y - 0.5 + 0.3 * i), (3.3, y - 0.35 + 0.3 * i)], color="muted", width=0.6)
    c.text((2.8, y + 1.0), "cotton wool", pos="above", gap=1)
    # the paper box with the powder
    c.polygon([(5.6, y - 0.62), (9.2, y - 0.62), (9.2, y + 0.3), (5.6, y + 0.3)], fill=PAPER, color="ink", width=0.8)
    c.polygon([(5.75, y - 0.48), (9.05, y - 0.48), (9.05, y - 0.08), (5.75, y - 0.08)], fill=POWDER, color="ink", width=0.5)
    c.text((7.4, y + 1.0), "thorium oxide in paper", pos="above", gap=1)
    # the rod, its insulator and the two instruments
    c.segment((13.2, y), (18.4, y), color="ink", width=2.6)
    c.segment((17.4, y), (17.4, 1.3), color="ink", width=1.0)
    c.polygon([(17.1, y - 2.15), (17.7, y - 2.15), (17.7, y - 1.65), (17.1, y - 1.65)], fill="white", color="ink", width=0.8)
    c.circle((17.4, 0.75), 0.62, fill="white", color="ink", width=1.0)
    c.segment((17.2, 0.4), (17.65, 1.15), color=RED, width=1.1)
    c.text((18.1, 0.75), "electrometer", pos="right", gap=3)
    c.segment((13.4, y - 1.9), (13.4, 1.15), color="ink", width=1.0)
    c.segment((13.0, 1.15), (13.8, 1.15), color="ink", width=1.0)
    c.segment((13.15, 0.8), (13.65, 0.8), color="ink", width=2.2)
    c.segment((13.4, 0.8), (13.4, 0.1), color="ink", width=1.0)
    for i, w in enumerate((0.5, 0.32, 0.15)):
        c.segment((13.4 - w, 0.1 - 0.17 * i), (13.4 + w, 0.1 - 0.17 * i), color="ink", width=1.0)
    c.text((12.8, 0.95), "100 V", pos="left", gap=3)
    c.text((15.9, y + 2.1), "metal cylinder with a rod", pos="above", gap=1)
    # the stream of air and the gas
    c.arrow((-1.2, y), (1.1, y), color=BLUE, width=1.6)
    c.text((-0.1, y + 0.3), "air", pos="above", gap=1, color=BLUE)
    c.arrow((20.0, y + 0.85), (21.4, y + 0.85), color=BLUE, width=1.3)
    dots = [(6.3, 0.52), (7.6, 0.55), (8.7, 0.5), (9.7, 0.2), (10.2, -0.4), (10.8, 0.45), (11.4, -0.1), (11.9, 0.35), (12.8, 0.9), (13.3, -0.8), (13.9, 1.3),
            (14.4, 0.6), (14.9, -1.3), (15.3, 1.0), (15.9, -0.6), (16.3, 1.45), (16.8, 0.5), (17.0, -1.1), (17.9, 1.1), (18.3, -0.7), (18.9, 0.4),
            (19.1, -1.4), (18.8, 1.5)]
    for x, d in dots:
        c.circle((x, y + d), 0.11, fill=RED, color=RED, width=0.3)
    c.text((10.9, y - 1.0), "the gas", pos="below", gap=2, color=RED)
