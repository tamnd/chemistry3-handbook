"""F4, Chapter 13, fig:wor-roots. Ten roots for ten digits, and the temporary name of element 117 built from three of them.
The moving form is interactive/temporary-name-maker."""

from _f4_world import COUNT, MARK, ROOTS, STRUT, page, tag, temporary, word

from chb.figlib import FULL, figure


@figure("f4-13-number-roots", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Ten digits and their roots: 0 nil, 1 un, 2 bi, 3 tri, 4 quad, 5 pent, 6 hex, 7 sept, 8 oct, 9 enn. Below, element 117: un, "
            "un, sept and the ending ium make ununseptium, symbol Uus.")
def number_roots(c):
    page(c, FULL, 2.2)
    for d, root in enumerate(ROOTS):
        x = 0.1 + d * 1.327
        tag(c, x, 4.0, root, 1.24, MARK if str(d) in "117" else None)
        c.text((x + 0.62, 4.98), str(d), color=COUNT)
    c.text((0.1, 2.45), STRUT + "element", pos="right", gap=0)
    for i, d in enumerate("117"):
        c.text((2.55 + 1.4 * i, 2.95), d, color=COUNT)
    word(c, 1.85, 2.05, [("un", 1.4, MARK, "u"), ("un", 1.4, MARK, "u"), ("sept", 1.4, MARK, "s"), ("ium", 1.2, None, "ending")])
    c.arrow((7.5, 2.36), (8.25, 2.36), width=1.2)
    name, symbol = temporary(117)
    c.text((8.4, 2.36), STRUT + name, pos="right", gap=0, color=MARK)
    c.text((11.1, 2.36), STRUT + "symbol", pos="right", gap=0)
    c.label((12.75, 2.36), rf"\mathrm{{{symbol}}}", pos="center", size="Large", color=MARK)
    c.text((0.1, 0.65), STRUT + "Ten roots with ten different first letters: a symbol never means two numbers.", pos="right", gap=0, color="mutedtext")
