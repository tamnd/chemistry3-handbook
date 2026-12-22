"""F4, Chapter 8, fig:chn-name-to-drawing. From the name 3-ethyl-2-methylpentane to the drawing in four frames."""

from _f4_chain import CHAIN, SIDE, WHERE, along, best_chain, dots, name_of, numbers, page

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/3-ethyl-2-methylpentane.yaml")
CHAIN5 = molecules.structure("structures/pentane.yaml")
assert name_of(MOL) == "3-ethyl-2-methylpentane" and MOL.formula == "C8H18"
SAY = ("pentane: draw five", "number the corners", "3-ethyl, 2-methyl", "count: 5 + 2 + 1 = 8")


@figure("f4-08-name-to-drawing-steps", size=(FULL, 1.6), aspect="auto", kind="structure",
        alt="Four frames. First a zigzag of five carbons. Then the numbers 1 to 5 at its carbons. Then an ethyl group is added at carbon 3 and "
            "a methyl group at carbon 2, in another colour. In the last frame the finished skeleton has eight carbons with a dot on each.")
def name_to_drawing_steps(c):
    page(c, FULL, 1.6)
    whole = along(MOL)
    chain = best_chain(MOL)
    for k, say in enumerate(SAY):
        x = 0.35 + 3.36 * k
        at = (x, 1.75 + 0.36)
        if k < 2:
            d = molecules.skeletal(c, along(CHAIN5), at)
            if k:
                numbers(c, d, [1, 2, 3, 4, 5], WHERE)
        else:
            start = [n for n in range(1, 9)].index(1)
            assert chain[0] == 1 and start == 0
            d = molecules.skeletal(c, whole, at)
            side = [n for n in range(1, 9) if n not in chain]
            if k == 2:
                numbers(c, d, chain, WHERE)
                for b in whole.bonds:
                    if {b.a + 1, b.b + 1} & set(side):
                        c.segment(d.at[b.a], d.at[b.b], color=SIDE, width=1.9)
            else:
                dots(c, d, chain, CHAIN)
                dots(c, d, side, SIDE)
        c.text((x + 1.25, 0.4), rf"\strut {say}", color="mutedtext")
        c.text((x - 0.1, 3.75), rf"\textbf{{{k + 1}}}", color="mutedtext")
