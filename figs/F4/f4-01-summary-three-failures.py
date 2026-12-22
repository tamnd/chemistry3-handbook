"""F4, Chapter 1, fig:nam-three-failures. The three ways in which a name fails: an example, the harm, and what helps."""

from _f4_names import COUNT, MARK, MINUS, STRUT, card, page, tint

from chb.figlib import FULL, figure

ROWS = (("one thing, many names", ("baking soda", "E 500(ii)"), "costs time", "look for a formula", "or a number", COUNT),
        ("one name, many things", ("soda",), "somebody takes the wrong one", "ask: which one?", "find the formula", MINUS),
        ("a name that misleads", ("sugar of lead",), "somebody trusts a poison", "ask what is inside,", "not how it sounds", MINUS))


@figure("f4-01-summary-three-failures", size=(FULL, 2.5), aspect="auto", kind="map",
        alt="A table with three rows. One thing, many names, as baking soda and E 500(ii): costs time; look for a formula or a "
            "number. One name, many things, as soda: somebody takes the wrong one; ask which one, and find the formula. A name that misleads, "
            "as sugar of lead: somebody trusts a poison; ask what is inside.")
def summary_three_failures(c):
    page(c, FULL, 2.5)
    for x, words in ((2.05, "how it fails"), (6.85, "what it does"), (11.4, "what helps")):
        c.text((x, 6.0), STRUT + words, color="mutedtext")
    for k, (head, names, harm, a, b, colour) in enumerate(ROWS):
        y0 = 3.85 - 1.88 * k
        c.rounded_rect(0.08, y0, 13.38, y0 + 1.75, 0.1, color=colour, width=0.8, fill=tint(colour, 0.95))
        c.text((2.25, y0 + 1.33), STRUT + head, color=colour)
        for i, name in enumerate(names):
            card(c, 2.25 + (2 * i - 1) * 1.02 if len(names) > 1 else 2.25, y0 + 0.55, name, 1.95 if len(names) > 1 else 2.4)
        c.text((6.95, y0 + 0.87), STRUT + harm)
        c.arrow((9.35, y0 + 0.87), (9.85, y0 + 0.87), color=MARK)
        c.text((11.6, y0 + 1.15), STRUT + a, color=MARK)
        c.text((11.6, y0 + 0.6), STRUT + b, color=MARK)
