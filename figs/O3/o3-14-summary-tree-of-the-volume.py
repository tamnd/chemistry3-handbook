"""O3, Chapter 14: summary tree of the volume."""

from _o3_14_draw import FULL, page, A, FILL, lines, OUT, PASS, tint, VALLEY, words, figure


@figure("o3-14-summary-tree-of-the-volume", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A chain of six questions from the top to the bottom. Which step decides, with the rate law of Chapters 4 and 5. "
            "What breaks at the highest pass, with heavy atoms, Chapter 8. Is there a charge, with slopes, Chapter 7. Is "
            "there an ion pair, with the hand, Chapter 11. Does a neighbour help, Chapter 12. The last box asks for a pass or "
            "a valley, Chapters 13 and 14, with two arrows: rates and products to the pass, cold spectra and crystals to the "
            "valley.")
def summary_tree_of_the_volume(c):
    page(c, FULL, 3.6)
    rows_ = [("the rate law, a trap", "1, 5", "a step that needs a partner the rate does not know"),
             ("a heavy atom", "8", "a bond that breaks at the highest pass, or one that does not"),
             ("a slope, a solvent", "4, 7", "the wrong charge near the ring at the pass"),
             ("two known rates", "10", "a step on paper that is too slow"),
             ("the hand", "11", "one free ion for all molecules"),
             ("a third molecule", "3, 12", "a neighbour that does not help")]
    words(c, 0.3, 8.8, "tool", "mutedtext", "right")
    words(c, 5.35, 8.8, "chapter", "mutedtext")
    words(c, 6.5, 8.8, "it can rule out", "mutedtext", "right")
    for i, (t, n, out) in enumerate(rows_):
        y = 8.2 - 0.88 * i
        c.rounded_rect(0.1, y - 0.3, 4.6, y + 0.3, 0.1, color=A, width=1.0, fill=tint(A, 0.9), layer=FILL)
        words(c, 0.3, y, t, pos="right")
        words(c, 5.35, y, n, "mutedtext")
        c.segment((5.95, y), (6.3, y), color=OUT, width=0.9)
        words(c, 6.5, y, out, pos="right")
        c.arrow((2.35, y - 0.3), (2.35, y - 0.58 if i < 5 else 2.9), color="ink", width=0.9)
    c.rounded_rect(0.1, 2.2, 4.6, 2.9, 0.1, color="ink", width=1.6, fill="white", layer=FILL)
    words(c, 2.35, 2.55, "Pass or valley?")
    words(c, 5.35, 2.55, "13, 14", "mutedtext")
    for x, ink, say in ((0.4, PASS, ["a pass: rates, products, watchers", "It says how the ion is made."]), (7.0, VALLEY, ["a valley: cold spectra, crystals", "It says what the ion is."])):
        c.rounded_rect(x, 0.15, x + 6.1, 1.35, 0.1, color=ink, width=1.1, fill=tint(ink, 0.92), layer=FILL)
        lines(c, x + 3.05, 0.75, say, ink)
    c.arrow((2.35, 2.2), (2.35, 1.38), color=PASS, width=1.0)
    c.arrow((4.0, 2.2), (8.2, 1.38), color=VALLEY, width=1.0)
