"""E1, Chapter 7, fig:bak-cake-too-brown. Three cakes with too little, enough and too much baking soda, as a scheme."""

from _e1_07 import CRUST, DOUGH, page, slice_of_cake

from chb.figlib import FULL, figure

H = 2.07
COLOURS = "real"
YELLOW, DARK = "#C9A800", "#4A2408"


@figure("e1-07-cake-too-brown", size=(FULL, H), kind="drawing",
        alt="Three cakes cut through. The first is low and dense, with too little gas. The second is high with a pale crumb and a light brown crust. The third has a yellow "
            "crumb and a dark crust, and its top has sunk a little.")
def cake_too_brown(c):
    page(c, FULL, H, 0.41)
    c.segment((0.2, 1.75), (13.2, 1.75), color="muted", width=1.2)
    slice_of_cake(c, 0.6, 1.8, 3.4, 1.9, DOUGH, 0.66, CRUST, 2.4, n=36, r=(0.03, 0.07), seed=2)
    slice_of_cake(c, 5.0, 1.8, 3.4, 3.7, DOUGH, 0.72, CRUST, 2.4, n=90, r=(0.05, 0.14), seed=3)
    slice_of_cake(c, 9.4, 1.8, 3.4, 3.3, YELLOW, 0.5, DARK, 3.4, n=60, r=(0.06, 0.2), seed=4, dent=0.55)
    for x, a, b in ((2.3, "too little powder", "low and dense"), (6.7, "right", "light"), (11.1, "too much baking soda", "yellow, dark, soapy")):
        c.text((x, 1.2), a)
        c.text((x, 0.6), b, color="mutedtext")
