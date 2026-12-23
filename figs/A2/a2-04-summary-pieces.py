"""A2, Chapter 4, fig:frg-summary. Butanal, its peaks, and a reason beside three of them."""

from _a2_04 import FULL, GREY, ION, SINGLE, figure, mass, page, put, tex, words

WHY = (("72", "the whole molecule"), ("44", "a hydrogen atom jumped, " + tex("C2H4") + " left"), ("43", "one cut, a piece of 29 left"))


@figure("a2-04-summary-pieces", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="The formula of butanal and its spectrum with bars at 29, 43, 44, 57 and 72. Three of them are in colour and have a reason: 72 is the "
            "whole molecule, 44 forms when a hydrogen atom jumps and ethene leaves, and 43 forms when one bond is cut and a piece of 29 leaves.")
def summary(c):
    page(c, FULL, 2.8)
    put(c, "butanal", 3.0, 6.0, 0.7)
    words(c, 3.0, 5.05, "butanal, 72")
    s = mass(c, (0.3, 5.9, 1.25, 4.0), (), 24, 78, range(30, 79, 10), mark=False)
    for m, h in SINGLE["butanal"]:
        s.bar(m, h / 100, ION if m in (43, 44, 72) else GREY, width=2.8)
        s.name(m, h / 100, str(m), dx={43: -0.2, 44: 0.12}.get(m, 0), colour=ION if m in (43, 44, 72) else "mutedtext")
    for k, (number, why) in enumerate(WHY):
        y = 5.65 - 1.7 * k
        c.rounded_rect(6.7, y - 0.6, 13.3, y + 0.6, 0.12, color=GREY, width=0.8, fill="white")
        words(c, 7.3, y, number, colour=ION, size="large")
        c.text((7.9, y), r"\strut " + why, pos="right")
