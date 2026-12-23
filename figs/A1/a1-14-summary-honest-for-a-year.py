"""A1, Chapter 14, fig:qua-summary. Test, chart, compare, tell, and back to the start, with the error that each one finds."""

from _a1_14 import ANALYTE, INDICATOR, PRODUCT, TITRANT, Chart, card, lines, page, vial, words

from chb.figlib import FULL, figure

PARTS = ((0.1, "1. Test", "before the first day", "a method that does", "not fit the question", ANALYTE), (3.45, "2. Chart", "every day", "that today is", "not like before", TITRANT),
         (6.8, "3. Compare", "a few times a year", "that you are", "wrong every day", INDICATOR), (10.15, "4. Tell", "each time", "an answer to", "another question", PRODUCT))


@figure("a1-14-summary-honest-for-a-year", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four fields with arrows from one to the next and an arrow back below. Test, before the first day: finds a method that does not fit the question. Chart, every day: finds that today is not like before. Compare, a few times a "
            "year: finds that you are wrong every day. Tell, each time: finds an answer to another question.")
def year(c):
    page(c, FULL, 2.6)
    for k, (x, head, when, a, b, ink) in enumerate(PARTS):
        card(c, x, 1.35, x + 3.2, 6.45, colour=ink, strong=True)
        words(c, (x + 1.6, 6.05), r"\textbf{" + head + "}", colour=ink)
        words(c, (x + 1.6, 5.55), when, colour="mutedtext")
        for y, t in ((2.42, "finds:"), (2.02, a), (1.62, b)):
            words(c, (x + 1.6, y), t, size="footnotesize", colour="mutedtext" if t == "finds:" else "ink")
        c.polygon([(x + 0.2, 2.75), (x + 3.0, 2.75), (x + 3.0, 5.15), (x + 0.2, 5.15)], fill="white", color=None)
        if k < 3:
            c.arrow((x + 3.0, 3.95), (x + 3.6, 3.95), color="ink", width=1.4)
    for j, t in enumerate(("only this one", "how little?", "all of it?", "how close?")):
        c.path([(0.45, 4.78 - 0.55 * j), (0.55, 4.66 - 0.55 * j), (0.78, 4.95 - 0.55 * j)], color=ANALYTE, width=1.4)
        words(c, (0.95, 4.8 - 0.55 * j), t, pos="right")
    Chart(c, (3.65, 2.9, 6.45, 5.0), 9).points((0.6, -0.9, 0.2, 1.1, -0.4, -1.3, 0.8, 3.6, 0.1), r=0.07)
    for j, h in enumerate((4.1, 3.95, 4.05, 4.65, 4.0)):
        vial(c, 7.35 + 0.53 * j, 2.85, h=0.6)
        c.circle((7.35 + 0.53 * j, h), 0.08, n=18, fill=INDICATOR, color=None)
    c.segment((7.1, 4.03), (9.75, 4.03), color="ink", width=0.9)
    lines(c, 11.75, 4.6, ("what was found", "how sure it is", "what it means"), step=0.62)
    c.path([(11.75, 1.3), (11.75, 0.75), (1.7, 0.75)], color="ink", width=1.4)
    c.arrow((1.7, 0.75), (1.7, 1.3), color="ink", width=1.4)
    words(c, (6.73, 0.4), "a new question, a new bottle, a new year", colour="mutedtext")
