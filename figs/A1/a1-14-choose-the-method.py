"""A1, Chapter 14, fig:qua-choose. Four questions that lead to a method, and where this volume has it."""

from _a1_14 import ANALYTE, GREY, INDICATOR, METAL, PRODUCT, TITRANT, card, lines, page, tint, words

from chb.figlib import FULL, figure

ASK = (("How much?", ("a gram", "or a trace")), ("In what?", ("clear water", "or mud")), ("What price?", ("cents", "or a machine")), ("How soon?", ("now", "or next week")))
WAYS = (("weigh a solid", "Ch. 9", "more than 1 percent", "days", METAL), ("titrate", "Ch. 5, 7, 8", "0.1 mmol/L and more", "an hour", TITRANT), ("read a colour", "Ch. 10", "1 mg/L or less", "an hour", INDICATOR),
        ("use an electrode", "Ch. 12", "0.1 mg/L and more", "minutes", ANALYTE), ("use a test strip", "Ch. 10", "yes, no, or about", "a minute", PRODUCT))


@figure("a1-14-choose-the-method", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Four fields with questions: how much, in what, what price, how soon. An arrow leads from them to a table with five methods: weigh a solid, more than one percent, days; titrate, 0.1 millimole in a litre and more, an hour; read a "
            "colour, one milligram in a litre or less, an hour; use an electrode, minutes; use a test strip, a minute.")
def choose(c):
    page(c, FULL, 3.1)
    for k, (head, rows) in enumerate(ASK):
        x = 0.1 + 3.36 * k
        card(c, x, 5.85, x + 3.15, 7.7, colour=GREY)
        words(c, (x + 1.58, 7.3), r"\textbf{" + head + "}")
        lines(c, x + 1.58, 6.75, rows)
        c.arrow((x + 1.58, 5.8), (x + 1.58, 5.25), color="muted", width=1.2)
    for x, t in ((0.5, "method"), (3.9, "in this volume"), (6.7, "good for"), (11.0, "takes")):
        words(c, (x, 4.85), t, pos="right", colour="mutedtext")
    for k, (name, where, much, time, ink) in enumerate(WAYS):
        y = 4.1 - 0.87 * k
        c.rounded_rect(0.1, y - 0.36, 13.32, y + 0.36, 0.1, fill=tint(ink, 0.92), color=None)
        c.rounded_rect(0.1, y - 0.36, 0.3, y + 0.36, 0.05, fill=ink, color=None)
        for x, t in ((0.5, r"\textbf{" + name + "}"), (3.9, where), (6.7, much), (11.0, time)):
            words(c, (x, y), t, pos="right")
