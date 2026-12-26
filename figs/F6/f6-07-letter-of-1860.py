"""F6, Chapter 7, fig:krl-letter. The letter of June 1860 in short form: what it hopes and what it does not promise."""

from _f6_07 import CREAM, FULL, GREY, SLIP, SOURCE, WOOD, box, figure, page, say


@figure("f6-07-letter-of-1860", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A letter with a seal, June 1860, in three languages, with 45 names. Beside it two lists. It hopes for: one meaning for "
            "atom, molecule and equivalent; one way of writing; one way of naming. It does not promise: an end of all quarrels; "
            "resolutions that bind everybody; an answer for those who stay at home.")
def letter_of_1860(c):
    page(c, FULL, 2.7)
    c.polygon([(0.1, 0.35), (4.3, 0.1), (4.55, 6.35), (0.35, 6.6)], color=WOOD, fill=CREAM, width=1.2)
    say(c, 2.4, 5.75, "June 1860", size="normalsize")
    for k in range(6):
        c.segment((0.85, 5.0 - 0.36 * k), (4.0 - 0.5 * (k == 5), 4.95 - 0.36 * k), color=GREY, width=0.7)
    say(c, 2.3, 2.45, ["French, English", "and German"], color=GREY)
    say(c, 2.1, 1.2, rf"\textbf{{45 names}}", color=SOURCE)
    c.circle((3.55, 0.95), 0.36, n=40, color="#8E2A23", fill="#B4433B", width=1.2)
    for y, ink, head, words in ((6.3, SOURCE, "It hopes for", ["one meaning for atom, molecule and equivalent", "one way of writing formulas", "one way of naming substances"]),
                                (2.95, SLIP, "It does not promise", ["an end of all disagreements at once", "resolutions by which everyone must abide", "to speak for those who are not there"])):
        say(c, 5.3, y, rf"\textbf{{{head}}}", pos="right", color=ink, size="normalsize")
        for k, line in enumerate(words):
            v = y - 0.72 - 0.62 * k
            c.circle((5.45, v), 0.07, n=16, color=ink, fill=ink)
            say(c, 5.75, v, line, pos="right")
    assert box
