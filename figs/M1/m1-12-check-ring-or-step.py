"""M1, Chapter 12, fig:rop-check-ring-or-step. Three units and the monomers of one maker for each."""

from _m1_12 import FULL, GREY, W, brackets, figure, page, panel, piece, shape, words

ROWS = (("A", ["O", "C", "C", "C", "C", "C", "CO"], ("epsilon-caprolactone",), 5.15, 1.95, 0.6, False, 0.62),
        ("B", ["O", "C", "C", "O", "CO", "P", "CO"], ("ethane-1-2-diol", "terephthalic-acid"), 2.25, 2.7, 0.93, True, 0.53),
        ("C", ["O", "CM", "CO"], ("lactic-acid",), 0.1, 1.95, 0.75, False, 0.62))


@figure("m1-12-check-ring-or-step", size=(FULL, 3.15), kind="mechanism",
        alt="Three rows. A: a unit with an oxygen atom, five CH2 groups and a C=O group; the monomer is a ring of seven atoms. B: the unit of PET; the monomers are a diol and terephthalic acid. C: the unit of polylactide; the monomer is lactic acid.")
def f(c):
    page(c, FULL, 3.15)
    words(c, 4.0, 7.5, r"\textbf{the unit}")
    words(c, 10.6, 7.5, r"\textbf{the monomers of the maker}")
    for name, tokens, made, y0, high, low, up, b in ROWS:
        mid = y0 + high / 2
        panel(c, 0.05, y0, W - 0.05, y0 + high, k=0.95)
        words(c, 0.45, mid, r"\textbf{" + name + "}")
        wide = 0.866 * b * (len(tokens) + 1 + (2 if "P" in tokens else 0))
        _, at = piece(c, tokens, 4.0 - wide / 2, y0 + low, bond=b, up=up)
        n = len(tokens)
        brackets(c, (at(-1)[0] + at(0)[0]) / 2 - 0.08, y0 + 0.25, (at(n)[0] + at(n - 1)[0]) / 2 + 0.05, y0 + high - 0.2)
        c.arrow((8.1, mid), (7.4, mid), color=GREY, width=1.1)
        if len(made) == 1:
            shape(c, made[0], 10.6, mid, bond=0.52)
        else:
            shape(c, made[0], 9.35, mid, bond=0.45)
            words(c, 10.42, mid, "+", GREY)
            shape(c, made[1], 11.95, mid, bond=0.42)
