"""F3, Chapter 10, fig:odd-line-in-the-report. A value that is not used stays in the table, with a mark and a note."""

from _f3_10 import FAR, PRINTED

from chb.figlib import WIDE, figure

FIRST = 14


@figure("f3-10-line-in-the-report", size=(WIDE, 3.2), kind="drawing",
        alt="A page of a report with a table of six results, places 14 to 19: 3.37, 3.03, 3.03, 28.95 in brackets with the letter a, 3.77 and "
            "3.4. Below the table the note a: not used for the mean, test of Grubbs, 5 percent, no cause found.")
def line_in_the_report(c):
    part = PRINTED[FIRST - 1:FIRST + 5]
    assert part[3] == "28.95"
    c.polygon([(0, 0), (7.2, 0), (7.2, 5.7), (0, 5.7)], fill="#FBF9F3", color="muted", width=0.7)
    c.text((0.5, 5.25), "place", pos="right", color="muted", gap=0)
    c.text((3.9, 5.25), "copper in µg/g", pos="center", color="muted", gap=0)
    c.segment((0.4, 4.95), (6.8, 4.95), width=0.7)
    for k, v in enumerate(part):
        y = 4.62 - 0.5 * k
        c.text((0.85, y), str(FIRST + k), pos="center", gap=0)
        odd = v == "28.95"
        c.text((3.9, y), f"({v}) $^{{a}}$" if odd else v, pos="center", color=FAR if odd else "ink", gap=0)
    c.segment((0.4, 1.8), (6.8, 1.8), width=0.7)
    c.text((0.5, 1.1), "$^{a}$ Not used for the mean.", pos="right", color=FAR, gap=0)
    c.text((0.5, 0.55), "Test of Grubbs, 5 percent. No cause was found.", pos="right", color=FAR, gap=0)
