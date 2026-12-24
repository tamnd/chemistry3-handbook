"""O2, How to use this book, fig:o2-word. One full mechanism, with the letter of a move at each step that has one."""

from _o2 import CENTRE, IN, OUT, STRUT, TRAFFIC, corner, move, page, put, tint, word

from chb.figlib import FULL, figure, molecules

M = molecules.mechanism("mechanisms/hydroxide-and-methyl-ethanoate.yaml")
H = 3.5


def draw(c, k, x, y, spots):
    s = M.states[k - 1]
    d = put(c, lambda cc, p: molecules.state(cc, M, k, p, bond=0.86, letters=(3, 7)), x, y)
    for n, colour in spots:
        c.circle(d.atom(s.index[n] + 1), 0.25, color=colour, width=1.0, fill=None)
    return d


@figure("o2-00-word-of-a-reaction", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four states of an ester with hydroxide in two rows, with the word base in the corner. From 1 to 2 the pair of hydroxide goes to the carbon atom of C=O "
            "and a pair of C=O goes to oxygen: move A. From 2 to 3 a pair of the oxygen comes back and the group OCH3 leaves: move L. From 3 to 4 "
            "a proton goes from the acid to the ion that left. This step is grey and has no letter. At the bottom: the word of the reaction is A, L.")
def word_of(c):
    page(c, FULL, H)
    ya, yb = 7.1, 3.35
    draw(c, 1, 0.3, ya, ((2, IN), (4, CENTRE), (6, OUT)))
    draw(c, 2, 8.4, ya, ((2, IN), (4, CENTRE), (6, OUT)))
    draw(c, 3, 0.3, yb, ())
    draw(c, 4, 8.4, yb, ())
    for x, y, back, letter, say in ((6.0, ya, True, "A", "add"), (12.3, ya, False, "L", "leave"), (6.35, yb, False, "", "a proton moves")):
        ink = "ink" if letter else TRAFFIC
        if letter:
            molecules.reaction_arrow(c, (x, y), "<=>" if back else "->", 1.0)
        else:
            c.path([(x, y), (x + 1.0, y)], arrow="->", color=TRAFFIC, width=0.7)
        if letter:
            move(c, letter, x + 0.5, y + 0.6)
        c.text((x + 0.5, y - 0.45), STRUT + say, color=ink)
    corner(c, 13.4, 8.8, "base")
    c.segment((0.1, 1.15), (13.35, 1.15), color="light", width=0.8)
    c.text((0.3, 0.55), STRUT + "The word of this reaction:", pos="right", gap=0)
    end = word(c, "A L", 5.15, 0.55)
    c.text((end + 0.2, 0.55), STRUT + "Grey steps move protons and have no letter.", pos="right", color=TRAFFIC, gap=0)
