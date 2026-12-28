"""T4, Chapter 10, fig:ole-why-it-was-closed. Five old ways and what spoke against each, by our judgement."""

from _t4_10 import FULL, GREY, WRONG, figure, page, says, words

H = 2.9
ROWS = [("ethylene oxide over chlorine", "ofo"), ("ethanal from acetylene, mercury", "f.f"), ("butanal with cobalt", "of."), ("vinyl acetate from acetylene", "f.o"),
        ("vinyl chloride from acetylene, mercury", "f.f")]                                    # price, atoms, danger: f main reason, o smaller


@figure("t4-10-why-it-was-closed", size=(FULL, H), aspect="auto", kind="graph",
        alt="A table of dots with the columns price, atoms and danger. Ethylene oxide over chlorine: atoms full, price and danger open. Ethanal from acetylene: price and "
            "danger full. Butanal with cobalt: atoms full, price open. Vinyl acetate from acetylene: price full, danger open. Vinyl chloride from acetylene: price "
            "and danger full.")
def views(c):
    page(c, FULL, H)
    xs = (8.2, 10.1, 12.0)
    for x, name in zip(xs, ("the price", "the atoms", "the danger"), strict=True):
        words(c, x, 6.85, name)
    c.segment((0.2, 6.4), (13.2, 6.4), color="ink", width=1.0)
    for k, (name, marks) in enumerate(ROWS):
        y = 5.8 - 1.0 * k
        words(c, 0.3, y, name, pos="right")
        for x, m in zip(xs, marks, strict=True):
            if m != ".":
                c.circle((x, y), 0.22, n=40, fill=WRONG if m == "f" else "#ffffff", color=WRONG, width=1.6)
        c.segment((0.2, y - 0.5), (13.2, y - 0.5), color="#D4D4D8", width=0.6)
    c.circle((0.55, 0.55), 0.17, n=40, fill=WRONG, color=WRONG, width=1.4)
    words(c, 0.85, 0.55, "main reason", pos="right")
    c.circle((3.55, 0.55), 0.17, n=40, fill="#ffffff", color=WRONG, width=1.4)
    words(c, 3.85, 0.55, "smaller reason", pos="right")
    says(c, 13.2, 0.55, "our judgement")
    assert GREY
