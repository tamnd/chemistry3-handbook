"""O2, Chapter 12, fig:amn-opening. A plate with fish before and after the lemon, and what comes to the nose."""

from _o2_12 import LEMON, base, drop_of, fish, nose, page, panel, plate, slice_of, words

from chb.figlib import FULL, figure

H = 2.85
UP = ((1.3, 2.75), (2.35, 3.0), (3.3, 2.7), (1.75, 3.65), (2.9, 3.75), (3.75, 3.5), (2.4, 4.5), (3.4, 4.45), (3.95, 4.95), (2.95, 5.2))


@figure("o2-12-opening-fish-and-lemon", size=(FULL, H), aspect="auto", kind="story",
        alt="Two plates with the same fish, side by side. On the left ten small molecules with a pair of dots rise from the fish to a nose. On the right a slice of lemon lies on the fish. The "
            "molecules sit on the wet plate, each one with a plus sign, and the air under the nose is empty.")
def opening(c):
    page(c, FULL, H)
    for x0, title in ((0.1, "before the lemon"), (6.9, "after the lemon")):
        panel(c, x0, 0.75, x0 + 6.45, 7.1, "muted", 0.95)
        words(c, x0 + 3.22, 0.36, title)
        plate(c, x0 + 3.0, 1.65, 2.75, 0.52)
        fish(c, x0 + 2.75, 1.85, 1.35)
        nose(c, x0 + 4.75, 5.55, 1.15)
    for x, y in UP:
        base(c, 0.1 + x, y, r=0.17)
    slice_of(c, 6.9 + 3.35, 2.35, 0.5, LEMON)
    for x, y in ((3.1, 3.85), (3.65, 3.3), (2.6, 3.4)):
        drop_of(c, 6.9 + x, y, 0.13, LEMON, 0.55)
    for x, y in ((0.85, 1.55), (1.35, 1.38), (2.0, 1.3), (2.75, 1.26), (3.5, 1.28), (4.2, 1.38), (4.85, 1.5), (5.25, 1.75)):
        base(c, 6.9 + x, y, ion=True, r=0.15)
    words(c, 6.9 + 2.4, 5.6, "hardly any in the air", "muted")
