"""F4, Chapter 9, fig:grp-kitchen-acids. Lactic, malic and citric acid with their two names."""

from _f4_groups import KINDS, has, marked, page

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import text_size

ROW = ((2.1, has(molecules.structure("structures/lactic-acid.yaml"), "acid", "alcohol"), "yoghurt", "lactic acid", "hydroxy", "propan", "oic acid"),
       (6.0, has(molecules.structure("structures/malic-acid.yaml"), "acid", "acid", "alcohol"), "apple", "malic acid", "hydroxy", "butane", "dioic acid"),
       (10.75, has(molecules.structure("structures/citric-acid.yaml"), "acid", "acid", "acid", "alcohol"), "lemon", "citric acid", "hydroxy", "propane-", "1,2,3-tricarboxylic acid"))


@figure("f4-09-three-kitchen-acids", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Three skeletons. Lactic acid from yoghurt has one acid group and one OH, and is 2-hydroxypropanoic acid. Malic "
            "acid from apples has two acid groups and one OH, and is 2-hydroxybutanedioic acid. Citric acid from lemons has "
            "three acid groups and one OH, and is 2-hydroxypropane-1,2,3-tricarboxylic acid. The acid groups have red bands "
            "and the OH groups blue ones.")
def three_kitchen_acids(c):
    page(c, FULL, 2.3)
    red, blue = KINDS["acid"].colour[1:], KINDS["alcohol"].colour[1:]
    for x, mol, place, old, front, chain, end in ROW:
        c.text((x, 5.4), rf"\strut {place}", color="mutedtext")
        marked(c, mol, (x, 3.5), bond=0.66, r=0.2)
        c.text((x, 1.55), rf"\strut {old}")
        first = rf"2-\textcolor[HTML]{{{blue}}}{{\textbf{{hydroxy}}}}{chain}"
        last = rf"\textcolor[HTML]{{{red}}}{{\textbf{{{end}}}}}"
        plain = "2-" + front + chain
        lines = [(first, plain), (last, end)] if x > 9 else [(first + last, plain + end)]
        for k, (words, box) in enumerate(lines):
            c.text((x, 0.95 - 0.45 * k), rf"\strut {words}", size="footnotesize", box=text_size(box, "footnotesize"))
