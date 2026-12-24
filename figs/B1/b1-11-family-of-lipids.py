"""B1, Chapter 11, fig:lip-family. A fat, a phospholipid and cholesterol, with the oily part in ochre and the part for water in green."""

from _b1 import page
from _b1_11 import GREY, HEAD, TAIL, Bare, Phospholipid, heading, say
from chb.figlib import FULL, figure
from chb.figlib.molecules import structure

H = 3.25


def oily(name):
    """Ochre for all carbon atoms but the ester groups, which are grey."""
    m = structure(f"structures/{name}.yaml")
    ester = {k for b in m.bonds for k in (b.a, b.b) if m.atoms[b.a].symbol == "O" or m.atoms[b.b].symbol == "O"}
    return lambda k: "#374151" if k in ester else TAIL


@figure("b1-11-family-of-lipids", size=(FULL, H), kind="structure",
        alt="Three formulas. Left a fat: glycerol with three long ochre tails and no green part. Middle a phospholipid: a large green head at the top with a phosphate group and a nitrogen atom, and two ochre tails. Right cholesterol: four ochre rings that are joined, a short ochre tail, and one green OH group.")
def f(c):
    page(c, FULL, H)
    for x, name, words in ((2.55, "a fat", "no head: a store"), (7.0, "a phospholipid", "a large head: a skin"), (11.4, "cholesterol", "a tiny head: a stiff guest")):
        heading(c, x, 7.85, name)
        say(c, x, 0.45, words, GREY)
    for x in (4.95, 9.2):
        c.segment((x, 0.4), (x, 8.0), color="light", width=0.8)
    Bare(c, "tristearin", (2.42, 4.2), 0.247, turn=0, paint=oily("tristearin"))
    m = Phospholipid(c, (7.5, 4.95), b=0.3, turn=-90, letters=True, width=1.1)
    say(c, 8.0, m.n[1] + 0.05, "charges", HEAD, "right")
    Bare(c, "cholesterol", (11.35, 4.2), 0.5, turn=90, paint=lambda k: TAIL)
