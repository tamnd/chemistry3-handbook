"""O1, Chapter 9, fig:eli-share-cation. Shares of alkene without a strong base, from the papers of 1948."""

from _o1_09 import CENTRE, OUT, page, put_sk, table, tint, words

from chb.figlib import FULL, figure

V = {(r["substance"], r["ethanol_percent"], r["celsius"]): float(r["alkene_percent"]) for r in table("elimination-1948", "no-base")}
LEFT = ((V["2-chloro-2-methylpropane", "80", "65"], "the chloride"), (V["tert-butyldimethylsulfonium", "80", "65"], "the sulfur ion"))
RIGHT = (("2-bromopropane", 6), ("2-bromobutane", 5), ("3-bromopentane", 4))


@figure("o1-09-share-from-a-cation", size=(FULL, 2.7), kind="graph",
        alt="Bars for the share of alkene. Left, the same cation with three methyl groups: 36.3 percent from the chloride and 35.7 from the sulfur ion. Right, three "
            "bromides: 2-bromopropane with 6 hydrogen atoms 4.6, 2-bromobutane with 5 hydrogen atoms 8.5, 3-bromopentane with 4 hydrogen atoms 15.1.")
def shares(c):
    page(c, FULL, 2.7)
    base, scale = 1.75, 0.105
    bar = lambda x, v, colour: (c.polygon([(x - 0.6, base), (x + 0.6, base), (x + 0.6, base + scale * v), (x - 0.6, base + scale * v)],
                                          fill=tint(colour, 0.6), color="ink", width=0.8), words(c, x, base + scale * v + 0.28, r"%.1f \%%" % v))
    for x, (v, name) in zip((1.4, 4.1), LEFT, strict=True):
        bar(x, v, CENTRE)
        words(c, x, 1.35, name)
    words(c, 2.75, 0.55, r"one cation, 65 °C", "mutedtext")
    c.segment((0.3, base), (5.3, base), color="ink", width=0.8)
    c.segment((5.8, 0.3), (5.8, 6.5), color="light", width=0.7)
    for x, (name, n) in zip((7.1, 9.4, 11.7), RIGHT, strict=True):
        v = V[name, "60", "80"]
        bar(x, v, OUT)
        put_sk(c, name, x - 0.65 - 0.27 * (6 - n) * 0.5, base + scale * v + 1.5, 0.6)
        words(c, x, 1.35, f"{n} H can leave")
    words(c, 9.4, 0.55, r"three bromides, 80 °C", "mutedtext")
    c.segment((6.3, base), (12.9, base), color="ink", width=0.8)
