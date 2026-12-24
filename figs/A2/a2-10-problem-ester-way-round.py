"""A2, Chapter 10, fig:crs-ester. Three esters C4H8O2, for a problem."""

from _a2_10 import FULL, figure, page, suspect


@figure("a2-10-problem-ester-way-round", size=(FULL, 1.6), aspect="auto", kind="structure",
        alt="Three cards with the skeletons of methyl propanoate, ethyl ethanoate and propyl methanoate.")
def esters(c):
    page(c, FULL, 1.6)
    for k, (name, words) in enumerate((("methyl-propanoate", "methyl propanoate"), ("ethyl-acetate", "ethyl ethanoate"),
                                       ("propyl-methanoate", "propyl methanoate"))):
        suspect(c, f"structures/{name}.yaml", 2.25 + 4.48 * k, 2.03, 4.3, 3.9, words, k + 1, bond=0.82)
