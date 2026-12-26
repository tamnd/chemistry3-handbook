"""O3, Chapter 2: check one or mean."""

from _o3_02_draw import FULL, page, frame, LARGE_RING, lines, SMALL_RING, words, figure


@figure("o3-02-check-one-or-mean", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four questions on the left, two numbers on the right. A: with which bond does a reaction begin? B: what does it "
            "cost to take methane apart into five atoms? C: what does it cost to make CH3 from methane? D: how fast does "
            "methane react? The numbers are 438 kilojoules per mole, the first bond of methane, and 416, the mean of its four "
            "bonds.")
def check_one_or_mean(c):
    page(c, FULL, 2.5)
    for k, (a, t) in enumerate((("A", ["Which bond of a molecule", "does a reaction break first?"]), ("B", ["What does it cost to take methane", "apart into five atoms?"]),
                                ("C", ["What does it cost to make", "$\\mathrm{CH_3}$ from methane?"]), ("D", ["How fast does", "methane react?"]))):
        y = 5.45 - 1.45 * k
        frame(c, 0.2, y - 0.6, 7.2, y + 0.6)
        words(c, 0.6, y, r"\textbf{" + a + "}", LARGE_RING)
        lines(c, 1.05, y, t, pos="right")
        c.circle((7.6, y), 0.09, fill="white", color="ink", width=0.8)
    for y, e, t in ((4.7, "438 kJ/mol", ["the first bond", "of methane"]), (1.9, "416 kJ/mol", ["the mean of its", "four bonds"])):
        c.circle((9.4, y), 0.09, fill="white", color="ink", width=0.8)
        frame(c, 9.8, y - 0.9, 13.2, y + 0.9, SMALL_RING)
        words(c, 11.5, y + 0.52, e, SMALL_RING)
        lines(c, 11.5, y - 0.28, t)
