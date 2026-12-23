"""P3, Chapter 11, fig:osm-gas-rule. A gas and a solute side by side: what is alike and what is not."""

from _p3_11 import SUGAR, STEAM, page, words

from chb.figlib import FULL, figure, table


@figure("p3-11-rule-that-looks-like-a-gas", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table with a column for a gas in a box and one for sugar in water. Alike: the equation, pressure times volume is n R T, and that only the number of particles counts. Not alike: a gas has empty space between two hits, sugar has water all round; a gas presses on every wall, sugar needs a wall that lets water pass; the pressure of a gas is there, that of sugar has to be added.")
def rule(c):
    page(c, FULL, 2.6)
    table.Table(c, [["the equation", "$pV = nRT$", r"$\Pi V = nRT$"],
                    ["what counts", "the number of molecules", "the number of molecules"],
                    ["between two hits", "empty space", "water, without a gap"],
                    ["where it shows", "at every wall", "only at a wall for water"],
                    ["what the pressure is", "the push on the wall", "a push that you add"]],
                head=["", "a gas in a box", "sugar in water"], widths=[3.7, 4.6, 4.7], height=0.82, at=(0.23, 5.85), align=["left", "center", "center"]).rule(1, dash="dashed")
    words(c, 6.7, 6.25, "alike in the first two lines, not alike in the others", "mutedtext", size="footnotesize")
    assert SUGAR and STEAM
