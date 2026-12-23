"""A2, Chapter 4, fig:frg-explain-all. Toluene with a story for every peak, and with three peaks that carry the case."""

from _a2_04 import FULL, GREY, ION, cross, figure, hook, mass, page, record, tex, words

STORY = {39: "C3H3", 51: "C4H3", 63: "C5H3", 65: "C5H5", 89: "C7H5", 91: "C7H7", 92: "C7H8", 93: "C7H8 ?"}
PLACES = (0.6, 1.5, 2.4, 2.95, 3.5, 4.55, 5.5, 6.04)  # of the words, so that no line crosses another one
THREE = {91: "base peak", 92: "whole", 65: "a ring"}


@figure("a2-04-error-explain-all", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="The spectrum of toluene two times. Left, with a cross: every bar has a label with a formula and a line to it, and the labels crowd the page. "
            "Right, with a hook: only 91, 92 and 65 are in colour and have words, the base peak, the whole molecule and a ring. The other bars are grey.")
def wrong(c):
    page(c, FULL, 2.9)
    peaks = [(m, h) for m, h in record("TOLUENE", 3)]
    c.segment((6.73, 0.3), (6.73, 7.1), color="light", width=0.6)
    for x0, all_of_them in ((0.15, True), (7.0, False)):
        s = mass(c, (x0, x0 + 6.1, 1.1, 4.4), (), 34, 98, range(40, 98, 10), mark=False)
        high = {round(m): h / 100 for m, h in peaks}
        for n, h in high.items():
            s.bar(n, h, "ink" if all_of_them else ION if n in THREE else GREY, width=2.2)
        if all_of_them:
            for k, (n, f) in enumerate(STORY.items()):
                x, y = x0 + PLACES[k], 5.35 + 0.55 * (k in (1, 3, 6))
                c.segment((s.x(n), s.y(high.get(n, 0)) + 0.05), (x, y - 0.25), color=GREY, width=0.5)
                words(c, x, y, tex(f, "+" if "?" not in f else ""))
            cross(c, x0 + 0.3, 6.8, 0.19)
            words(c, x0 + 3.2, 6.8, "a story for each peak")
        else:
            hook(c, x0 + 0.3, 6.8, 0.22)
            words(c, x0 + 3.2, 6.8, "three peaks carry the case")
            words(c, s.x(91) - 0.75, s.y(1) - 0.1, "91", colour=ION)
            words(c, s.x(91) - 1.15, s.y(1) - 0.55, "base peak", colour=ION)
            c.segment((s.x(92), s.y(high[92]) + 0.08), (s.x(92), 5.05), color=ION, width=0.7)
            words(c, s.x(92) - 1.3, 5.3, "92, the whole molecule", colour=ION)
            words(c, s.x(65), s.y(high[65]) + 0.7, "65", colour=ION)
            words(c, s.x(65), s.y(high[65]) + 0.3, "a ring", colour=ION)
