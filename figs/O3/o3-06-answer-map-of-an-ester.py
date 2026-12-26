"""O3, Chapter 6: answer map of an ester."""

from _o3_06 import MARK, OUT, PASS, lines, np, page, the_map

from chb.figlib import FULL, figure


@figure("o3-06-answer-map-of-an-ester", size=(FULL, 2.75), aspect="auto", kind="phase-map",
        alt="The map of an ester with hydroxide. Below left the start, below right the tetrahedral intermediate, above right the acid and the ion of the alcohol, above left an acyl cation with "
            "two anions. A full road goes along the lower and the right edge. A dashed road cuts the corner.")
def answer_map_of_an_ester(c):
    page(c, FULL, 2.75)
    at = the_map(c, 4.45, 0.95, 4.9, names=("HO$-$C forms", "C$-$OR breaks"), corners=False)
    c.path([at(0, 0), at(1, 0), at(1, 1)], color=PASS, width=2.0, layer=MARK)
    c.arrow(at(1, 0.88), at(1, 1), color=PASS, width=2.0)
    a = np.linspace(0, 1, 40)
    c.path([at(t ** 0.62, t ** 1.6) for t in a], color=OUT, width=1.4, dash="dashed")
    c.arrow(at(0.965 ** 0.62, 0.965 ** 1.6), at(1, 1), color=OUT, width=1.4)
    lines(c, 3.0, 1.0, ["the start: ester", "and hydroxide"])
    lines(c, 11.45, 1.0, ["tetrahedral", "intermediate"], PASS)
    lines(c, 11.45, 5.8, ["the acid and", "RO$^-$"])
    lines(c, 2.9, 5.6, ["acyl cation", "with two anions"])
    lines(c, 11.45, 3.4, ["the road", "of Volume O2"], PASS)
    lines(c, *at(0.42, 0.62), ["OR leaves", "with ease"], OUT)
