"""O1, Chapter 14, fig:map-check-test. Three disputes and four experiments."""

from _o1_14 import INKS, page, tint, words

from chb.figlib import FULL, figure

H = 2.6
DISPUTES = [("1", "Does the C-H bond open in\nthe slowest step, or later?"), ("2", "Does the partner come from\nbehind, or from both sides?"),
            ("3", "Does the base take part\nin the slowest step, or not?")]
TESTS = [("A", "twice as much base,\nand the clock"), ("B", "one hand at the start,\nand the polarimeter"),
         ("C", "the melting point\nof the product"), ("D", "deuterium in the place of\nthis hydrogen, and the clock")]


@figure("o1-14-check-which-test", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left three disputes. 1: does the C-H bond open in the slowest step, or later? 2: does the partner come from "
            "behind, or from both sides? 3: does the base take part in the slowest step, or not? On the right four experiments. A: "
            "twice as much base, and the clock. B: one hand at the start, and the polarimeter. C: the melting point of the product. "
            "D: deuterium in the place of this hydrogen, and the clock.")
def which_test(c):
    page(c, FULL, H)
    for x0, x1, rows, colour in ((0.3, 6.1, DISPUTES, INKS[1]), (7.4, 13.1, TESTS, INKS[0])):
        step = 6.3 / len(rows)
        for k, (mark, say) in enumerate(rows):
            y = 6.45 - (k + 0.5) * step
            c.rounded_rect(x0, y - 0.62, x1, y + 0.62, 0.1, fill=tint(colour, 0.92), color=colour, width=0.8)
            words(c, x0 + 0.35, y, mark, colour)
            for i, t in enumerate(say.split("\n")):
                words(c, x0 + 0.75, y + 0.21 - 0.42 * i, t, pos="right")
