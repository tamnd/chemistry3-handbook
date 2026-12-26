"""P6, Chapter 6, fig:oph-puzzle. Which turns fit which spins: the product of the signs must be minus."""

from _p6_06 import EVEN, FULL, GREY, ODD, SMALL, STORE, page, tint, words

from chb.figlib import figure


def piece(c, x, y, w, h, side, bump, color):
    """A piece with a triangle on one side: outwards for plus, inwards for minus."""
    k = 0.38 * (1 if bump else -1)
    s = 1 if side == "right" else -1
    a, b = (x, x + w) if s > 0 else (x + w, x)
    c.path([(a, y), (b, y), (b, y + 0.35 * h), (b + s * k, y + 0.5 * h), (b, y + 0.65 * h), (b, y + h), (a, y + h)], closed=True,
           color=color, width=1.2, fill=tint(color, 0.88))


@figure("p6-06-puzzle-of-signs", size=(FULL, 3.1), kind="drawing",
        alt="Four pairs of puzzle pieces, turning on the left and spins on the right. A plus piece has a point, a minus piece has a "
            "notch. Even J with the one state fits. Odd J with the three states fits. Even J with the three states: two points "
            "meet. Odd J with the one state: two notches leave a hole.")
def f(c):
    page(c, FULL, 3.1)
    turns = {"even": ("even $J$", True, EVEN), "odd": ("odd $J$", False, ODD)}
    spins = {"one": ("one state", False, EVEN), "three": ("three states", True, ODD)}
    for x, y, a, b in ((0.4, 4.2, "even", "one"), (7.1, 4.2, "odd", "three"), (0.4, 1.0, "even", "three"), (7.1, 1.0, "odd", "one")):
        t, bump1, col1 = turns[a]
        s, bump2, col2 = spins[b]
        fit = bump1 != bump2
        gap = 0.0 if fit else (0.85 if bump1 else 0.12)
        w = 2.55
        piece(c, x, y, w, 1.6, "right", bump1, col1)
        piece(c, x + w + gap, y, w, 1.6, "left", bump2, col2)
        words(c, x + 1.15, y + 1.05, t, color=col1)
        words(c, x + 1.15, y + 0.5, "sign +" if bump1 else "sign −", size=SMALL, color=col1)
        words(c, x + w + gap + 1.4, y + 1.05, s, color=col2)
        words(c, x + w + gap + 1.4, y + 0.5, "sign +" if bump2 else "sign −", size=SMALL, color=col2)
        words(c, x + w + gap / 2, y - 0.42, "together minus: this exists" if fit else "together plus: this does not", size=SMALL,
              color="ink" if fit else GREY)
    words(c, 0.4, 7.1, "turning", pos="right", color=STORE)
    words(c, 5.5, 7.1, "spins", pos="left", color=STORE)
    words(c, 7.1, 7.1, "turning", pos="right", color=STORE)
    words(c, 12.2, 7.1, "spins", pos="left", color=STORE)
    words(c, 3.0, 6.35, "fits")
    words(c, 9.65, 6.35, "fits")
