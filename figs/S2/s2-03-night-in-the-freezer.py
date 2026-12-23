"""S2, Chapter 3, fig:bck-night-in-the-freezer. Evening, night and morning. Water in an open cup freezes."""

from _s2 import Art, page, strip
from _s2_03 import half_frozen, pot, window
from _s2_fridge import freezer_cut
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-night-in-the-freezer", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures of the same freezer, cut open, with an open plastic cup in it. A window over the freezer shows the time of the day. One, evening: the "
            "Sun is low, and the cup holds water. Two, night with a Moon: there is ice round the edge and on top, and still water in the middle. Three, morning "
            "with a high Sun: all the water is ice, and it stands a little higher.")
def night_in_the_freezer(c):
    page(c, FULL, 2.6)
    for k, (x0, y0, x1, y1) in enumerate(strip(c, 3, FULL, 2.6)):
        x = (x0 + x1) / 2
        window(Art(c, (x + 0.35, y1 - 1.05), 1.0), ("evening", "night", "morning")[k])
        freezer_cut(Art(c, (x, y0 + 0.35), 0.96))
        p = Art(c, (x, y0 + 0.72), 0.96)
        half_frozen(p) if k == 1 else pot(p, "cup", "water" if k == 0 else "ice", 1.5 if k == 0 else 1.64)
