"""T4, Chapter 8: one arrow struck out, and the whole balance below it"""

from _t4_08 import ACID_INK, band, cross, GREY, GYPSUM_INK, hook, MASS, page, PHOSPHATE_INK, ROCK_INK, says, WET, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-08-error-ore-becomes-product", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, struck out with a red cross: rock, one arrow, fertilizer. Below, with a green hook: 1.72 tonnes of rock, 1.67 tonnes of sulfuric acid and 0.61 of water go in, and 1.00 tonne of phosphoric acid, 2.93 tonnes of gypsum and 0.07 of hydrogen fluoride come out.")
def f(c):
    page(c, FULL, H)
    words(c, 3.6, 6.7, "rock", pos="left", colour=GREY)
    c.path([(3.9, 6.7), (8.1, 6.7)], color=GREY, width=1.6, arrow="->")
    words(c, 8.4, 6.7, "fertilizer", pos="right", colour=GREY)
    cross(c, 6.0, 6.7, 0.32, width=2.4)
    hook(c, 0.55, 5.3, 0.25)
    s, one = 0.72, WET["phosphoric acid"]
    goes_in = (("rock", ROCK_INK, 4.75), ("sulfuric acid", ACID_INK, 3.1), ("water", MASS, 1.75))
    out = (("phosphoric acid", PHOSPHATE_INK, 5.0), ("gypsum", GYPSUM_INK, 3.1), ("hydrogen fluoride", GREY, 1.45))
    total = sum(WET[n] for n, _, _ in goes_in) / one
    assert abs(total - sum(WET[n] for n, _, _ in out) / one) < 1e-3
    for rows, x0, x1 in ((goes_in, 3.2, 6.0), (out, 8.9, 6.0)):
        y = 3.35 + s * total / 2
        for name, ink, at in rows:
            much = WET[name] / one
            y -= s * much / 2
            if x0 < x1:
                band(c, (x0, at), (x1, y), s * much, ink)
                words(c, x0 - 0.15, at, [name, f"{much:.2f} t"], pos="left", colour=ink)
            else:
                band(c, (x1, y), (x0, at), s * much, ink)
                words(c, x0 + 0.15, at, [name, f"{much:.2f} t"], pos="right", colour=ink)
            y -= s * much / 2
    says(c, 13.3, 0.4, "computed")
