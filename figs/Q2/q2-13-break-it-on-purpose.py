"""Q2, Chapter 13, fig:aga-break. Five ways to break the folder and what the program finds."""
from _q2_13 import BAD, FULL, GOOD, INK, figure, lines, page, sign, card, tint

WAYS = (("two digits in a raw output change places", 1, 0, 1), ("the file of versions gets lost", 1, 1, 0), ("no seeds in the input, and a new list", 0, 1, 0),
        ("raw output changed, new table, new list", 0, 0, 0), ("the push was wrong from the first day", 0, 0, 0))


@figure("q2-13-break-it-on-purpose", size=(FULL, 2.6), kind="drawing",
        alt="Five lines, one for each way to break the folder, with three columns for the three questions: do the sums fit, are the words there, is the table the same. Two digits that change places are found by the sums and the table. A lost file of versions is found by the sums and the words. Missing seeds with a new list are found by the words. The last two ways are found by none.")
def chart(c):
    page(c, FULL, 2.6)
    for x, a, b in ((8.1, "do the", "sums fit?"), (9.8, "are the", "words there?"), (11.45, "same", "table?"), (12.8, "", "found?")):
        lines(c, x, 6.3, a, b, size="footnotesize", color="muted")
    c.segment((0.1, 5.5), (13.36, 5.5), color=INK, width=0.9)
    for k, (words, *hits) in enumerate(WAYS):
        y = 4.95 - 1.02 * k
        found = any(hits)
        card(c, 0.1, y - 0.44, 13.36, y + 0.44, color=GOOD if found else BAD, fill=tint(GOOD if found else BAD, 0.94), r=0.08)
        sign(c, 0.5, y, str(k + 1), color=GOOD if found else BAD)
        lines(c, 0.9, y, words, pos="right")
        for x, h in zip((8.1, 9.8, 11.45), hits, strict=True):
            lines(c, x, y, "no" if h else "yes", color=BAD if h else "ink")
        lines(c, 12.8, y, "yes" if found else "NO", color=GOOD if found else BAD)
