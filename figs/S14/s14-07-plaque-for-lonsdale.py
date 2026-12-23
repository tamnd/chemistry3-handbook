"""S14, Chapter 7, fig:rng-plaque. The plaque for Kathleen Lonsdale in Seven Kings, London."""

from _s14 import page

from chb.figlib import WIDE, figure, photo


@figure("s14-07-plaque-for-lonsdale", size=(WIDE, 3.1), kind="photograph",
        alt="A round blue plaque of English Heritage on a wall of pale bricks. White letters say: Dame Kathleen Lonsdale, 1903 to 1971, crystallographer "
            "and peace campaigner, lived here in early life.")
def plaque(c):
    page(c, WIDE, 3.1)
    photo.show(c, photo.read("photos/lonsdale-plaque"), 7.2, (1.8, 7.8), credit=False)
    c.text((5.4, 0.3), "Photograph: Spudgun67, CC BY-SA 4.0, cut to the plaque", size="tiny", color="mutedtext")
