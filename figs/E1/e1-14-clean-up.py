"""E1, Chapter 14, fig:day-clean-up. The colour goes with vitamin C, the liquid goes into the sink, the bottle behind a door."""

from _e1 import page
from _e1_14 import BLUE, CLEAR, STEEL, bottle, box, drop, jar, say, syringe

from chb.figlib import FILL, WIDE, figure, tint

COLOURS = "real"


@figure("e1-14-clean-up", size=(WIDE, 2.2), kind="drawing",
        alt="Three steps. Syringe V drops strong vitamin C into an open jar with blue liquid. The jar with a pale liquid is poured into a sink under a running tap. The closed bottle of tincture stands high in a cupboard with a door and a lock.")
def clean_up(c):
    page(c, WIDE, 2.2)
    for x, a, b in ((1.7, "until the blue is gone", "vitamin C"), (5.4, "with plenty of water", "the sink"), (9.1, "out of reach", "the tincture")):
        say(c, x, 0.8, b)
        say(c, x, 0.32, a, "muted")
    jar(c, 1.7, 1.3, 1.7, 1.7, 0.6, tint(BLUE, 0.3), lid=False)
    drop(c, 1.7, 3.2, 0.09, "#F0E3A0")
    syringe(c, 1.7, 3.55, 0.95, 0.18, 0.55, "#FBF3D0", "V")
    x = 5.4
    c.path([(x - 1.5, 2.3), (x - 1.25, 1.3), (x + 1.25, 1.3), (x + 1.5, 2.3)], closed=True, color="ink", width=1.1, fill="#EEF1F4", layer=FILL)
    c.path([(x + 1.35, 2.3), (x + 1.35, 4.5), (x + 0.45, 4.5), (x + 0.45, 4.1)], color="#8A94A3", width=5.0)
    c.segment((x + 0.45, 4.05), (x + 0.45, 1.75), color="#0284C7", width=3.0)
    c.path([(x - 1.5, 3.55), (x - 0.75, 3.1), (x - 0.25, 3.95), (x - 1.0, 4.4)], closed=True, color="ink", width=1.0, fill=CLEAR, layer=FILL)
    c.curve([(x - 0.75, 3.1), (x - 0.55, 2.9), (x - 0.45, 2.5), (x - 0.43, 1.85)], color="#7DB7DC", width=2.4)
    x = 9.1
    box(c, x - 1.3, 1.3, x + 1.0, 5.1, fill="#E8DAC4", width=1.1)
    c.segment((x - 1.3, 3.1), (x + 1.0, 3.1), color="ink", width=1.0)
    bottle(c, x - 0.25, 3.13, 1.75, 1.7, words="tincture")
    c.path([(x + 1.0, 1.3), (x + 1.5, 1.05), (x + 1.5, 5.35), (x + 1.0, 5.1)], closed=True, color="ink", width=1.0, fill="#D2BE9E", layer=FILL)
    c.circle((x + 1.27, 3.15), 0.09, color="ink", width=0.8, fill=STEEL)
