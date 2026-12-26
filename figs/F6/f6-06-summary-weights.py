"""F6, Chapter 6, fig:atw-summary. From an analysis over an assumption to a weight, with a volume and a heat as helpers."""

from _f6_06 import FULL, GREY, INK, SLIP, SOURCE, TODAY, W, balance, box, card, figure, page, say, tint


@figure("f6-06-summary-weights", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three boxes in a row with arrows: an analysis, 7 parts to 1; how many atoms, somebody decides; the weight of an atom, "
            "7 or 14. Under the middle box two helpers with arrows up: a volume, 2 to 1, only for gases; a heat, the product is "
            "about 6, only for solids.")
def summary_weights(c):
    page(c, FULL, 3.0)
    for x0, x1, ink, head, words in ((0.05, 3.85, SOURCE, "an analysis", ["7 parts of oxygen", "to 1 of hydrogen"]), (4.8, 8.66, SLIP, "how many atoms?", ["somebody has to", "decide"]),
                                     (9.61, W - 0.05, INK, "a weight", ["one atom of oxygen:", "7 or 14"])):
        card(c, x0, 4.35, x1, 7.4, ink)
        say(c, (x0 + x1) / 2, 6.85, rf"\textbf{{{head}}}", size="normalsize", color=ink)
        say(c, (x0 + x1) / 2, 5.95, words, lead=0.5)
    c.arrow((3.95, 5.8), (4.7, 5.8), color=INK, width=2.0)
    c.arrow((8.76, 5.8), (9.51, 5.8), color=INK, width=2.0)
    for x, ink, head, words in ((3.3, TODAY, "a volume", ["2 to 1", "only for gases"]), (10.16, TODAY, "a heat", ["heat times weight is about 6", "only for solids"])):
        card(c, x - 2.6, 0.05, x + 2.6, 2.6, ink)
        say(c, x, 2.15, rf"\textbf{{{head}}}", size="normalsize", color=ink)
        say(c, x, 1.35, words, lead=0.5)
    c.arrow((4.4, 2.75), (5.7, 4.2), color=TODAY, width=1.8)
    c.arrow((9.06, 2.75), (7.76, 4.2), color=TODAY, width=1.8)
    say(c, 6.73, 3.8, ["two facts of", "a second kind"], color=GREY)
    assert GREY and balance and box and tint
