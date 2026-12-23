"""S14, Chapter 9, fig:gec-gecko-on-glass. The foot of a gecko, seen through a pane of glass."""

from _s14 import page

from chb.figlib import WIDE, figure, photo


@figure("s14-09-gecko-on-glass", size=(WIDE, 3.0), kind="photograph",
        alt="The brown foot of a gecko, seen from below through a pane of glass. Five toes spread out like a star. Under each toe are two rows of pale bands that "
            "lie side by side like the steps of a ladder.")
def gecko(c):
    page(c, WIDE, 3.0)
    photo.show(c, photo.read("photos/gecko-foot-on-glass"), 6.6, (2.1, 7.6), bar=False, credit=False)
    c.text((5.4, 0.3), "Photograph: Bjørn Christian Tørrissen, CC BY-SA 3.0", size="tiny", color="mutedtext")
