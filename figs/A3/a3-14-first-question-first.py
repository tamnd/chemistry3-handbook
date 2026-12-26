"""A3, Chapter 14: first question first."""

from _a3_14 import RIGHT, lines, page, strike, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-first-question-first", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Five columns for the five questions about the tea. Under the first stand scale, flame, plasma, X-ray fluorescence, "
            "electrode and two pans, crossed out. Under the second infrared light. Under the third nothing. Under the fourth "
            "coloured light, glow and Raman light. Under the fifth thin layer, gas column and mass spectrometer. At the right one "
            "row is left: the liquid column.")
def first_question_first(c):
    page(c, FULL, 2.45)
    head = (["1  atoms,", "molecules,", "the whole?"], ["2  does", "it fit in?"], ["3  used up,", "a part?"], ["4  sees it", "among the", "others?"], ["5  how sure,", "what price?"])
    out = ((("scale", 0.9), ("flame", 0.9), ("plasma", 1.1), ("X-rays", 1.1), ("electrode", 1.5), ("two pans", 1.4)), (("infrared", 1.4),), (),
           (("coloured", 1.4), ("glow", 0.8), ("Raman", 1.1)), (("thin layer", 1.6), ("gas column", 1.8), ("mass spec.", 1.75)))
    for k in range(5):
        x = 1.25 + 2.2 * k
        c.rounded_rect(x - 1.05, 4.45, x + 1.05, 6.0, 0.12, color="#A16207", width=1.0, fill=tint("#A16207", 0.88))
        lines(c, x, 5.22 + 0.21 * (len(head[k]) - 1), head[k])
        for j, (t, w) in enumerate(out[k]):
            strike(c, x, 3.95 - 0.56 * j, t, w)
        if not out[k]:
            words(c, x, 3.95, "none", "mutedtext")
        c.arrow((x + 1.05, 5.22), (x + 1.17, 5.22), color="ink", width=0.9)
    c.rounded_rect(11.2, 4.45, 13.3, 6.0, 0.12, color=RIGHT, width=1.6, fill=tint(RIGHT, 0.85))
    lines(c, 12.25, 5.43, ["liquid", "column"], RIGHT)
    words(c, 12.25, 3.95, "one is left", RIGHT)
    for k, n in enumerate((8, 7, 7, 4, 1)):
        words(c, 1.25 + 2.2 * k, 0.42, f"{n} left")
