"""P9, Chapter 1: figures that are tables of words. Light or warmth, the four stories, the small print, the four sentences."""

from _p9_mea import DONE, FULL, GREY, INK, STAR, card, figure, grid, page, words

LIGHT = "#1D4ED8"


@figure("p9-01-light-or-warmth", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table of six changes. Sugar in a leaf, sight, and the fading of a poster need light. Bread that browns, a puddle that dries, and milk that turns sour need warmth only and go on in the dark.")
def light_or_warmth(c):
    """P9, Chapter 1, fig:mea-light-or-warmth."""
    page(c, FULL, 2.9)
    rows = (("a leaf makes sugar", "light", "no"), ("an eye sees a line of print", "light", "no"), ("a poster loses its colour at the window", "light", "hardly"),
            ("bread gets brown in an oven", "warmth", "yes"), ("a puddle dries on a stone in the Sun", "warmth", "yes"), ("milk turns sour", "warmth", "yes"))
    colors = {(k, 1): LIGHT if k < 3 else GREY for k in range(6)}
    grid(c, (0.4, 6.7, 9.0), 6.75, ("The change", "It needs", "In the dark, just as warm?"), rows, 0.98, first=0.95, colors=colors)


@figure("p9-01-check-photochemical-or-not", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Four cards. A: a head of lettuce grows under a glass roof. B: a puddle dries on a dark stone in the Sun. C: a red poster turns pale in a shop window. D: a pie gets brown under glowing bars in an oven.")
def stories(c):
    """P9, Chapter 1, fig:mea-check-stories."""
    page(c, FULL, 1.9)
    text = (("Lettuce makes", "sugar under", "a glass roof."), ("A puddle dries", "on a dark stone", "in the Sun."), ("A red poster", "turns pale in", "a shop window."), ("A pie gets brown", "under glowing", "bars in an oven."))
    for k, t in enumerate(text):
        x = 0.2 + 3.35 * k
        card(c, x, 0.4, x + 3.1, 4.4, color=GREY, fill="#FBFBFC")
        words(c, x + 1.55, 3.85, "\\textbf{" + "ABCD"[k] + "}", color=STAR)
        for j, s in enumerate(t):
            words(c, x + 1.55, 2.8 - 0.62 * j, s)


@figure("p9-01-small-print", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A table with four rows. A chain: one star, up to a million products. A molecule breaks in two: one star, two pieces. A photon that is lost: one star, no product. Two photons in a laser beam: one molecule takes two, and the simple law fails.")
def small_print(c):
    """P9, Chapter 1, fig:mea-small-print."""
    page(c, FULL, 2.8)
    rows = (("a chain", ("one photon, one star"), ("up to a million", "molecules of product"), "holds"),
            ("a break in two", ("one photon, one star"), ("two pieces", "of one molecule"), "holds"),
            ("a photon is lost", ("one photon, one star"), ("no product,", "only light or warmth"), "holds"),
            ("a strong laser", ("two photons, one star"), ("something that needs", "both photons"), "fails"))
    colors = {(k, 3): DONE if k < 3 else "#B91C1C" for k in range(4)}
    grid(c, (0.4, 3.7, 7.6, 11.6), 6.45, ("The case", "The first step", "What you find", "The law"), rows, 1.36, first=1.15, colors=colors)


@figure("p9-01-check-which-law", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four sentences. 1: The red light went through the glass and changed the dye on its way. 2: One photon excited two molecules at once. 3: A hundred photons were absorbed, and two molecules reacted. 4: One photon was absorbed, "
            "and a thousand molecules of product formed.")
def laws(c):
    """P9, Chapter 1, fig:mea-check-laws."""
    page(c, FULL, 2.5)
    text = (("The red light went through the glass as if it were empty,", "and it changed the dye on its way."), ("One photon came, and two molecules were excited by it.",), ("A hundred photons were absorbed, and two molecules reacted.",),
            ("One photon was absorbed, and a thousand molecules of product formed.",))
    for k, t in enumerate(text):
        y = 5.35 - 1.42 * k
        card(c, 0.2, y - 0.58, 13.3, y + 0.62, color=GREY, fill="#FBFBFC")
        words(c, 0.75, y, "\\textbf{" + str(k + 1) + "}", color=STAR)
        for j, s in enumerate(t):
            words(c, 1.4, y + 0.25 * (len(t) - 1) - 0.5 * j, s, pos="right", color=INK)
