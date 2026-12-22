"""F4, Chapter 9, fig:grp-ending-or-prefix. The same group in two jobs: ending and prefix."""

from _f4_groups import KINDS, cross, ending, has, marked, page

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import text_size

ROW = (("alcohol", has(molecules.structure("structures/propan-2-ol.yaml"), "alcohol"), has(molecules.structure("structures/lactic-acid.yaml"), "acid", "alcohol"), "propan-2-ol", "ol", "2-hydroxy", "propanoic acid"),
       ("ketone", has(molecules.structure("structures/acetone.yaml"), "ketone"), has(molecules.structure("structures/4-oxopentanoic-acid.yaml"), "acid", "ketone"), "propanone", "one", "4-oxo", "pentanoic acid"),
       ("amine", has(molecules.structure("structures/butan-1-amine.yaml"), "amine"), has(molecules.structure("structures/2-aminoethan-1-ol.yaml"), "amine", "alcohol"), "butan-1-amine", "amine", "2-amino", "ethan-1-ol"),
       ("halogen", None, has(molecules.structure("structures/1-chlorobutane.yaml"), "halogen"), "", "", "1-chloro", "butane"))


def tail_of(front):
    """The word of a prefix without its number."""
    return front.split("-")[1]


@figure("f4-09-ending-or-prefix", size=(FULL, 3.3), aspect="auto", kind="structure",
        alt="Four columns with two molecules each. An OH makes the ending of propan-2-ol, and in 2-hydroxypropanoic acid it "
            "is the prefix hydroxy. A C=O makes the ending of propanone, and in 4-oxopentanoic acid it is the prefix oxo. An "
            "NH2 makes the ending of butan-1-amine, and in 2-aminoethan-1-ol it is the prefix amino. Chlorine has no ending, "
            "and in 1-chlorobutane it is the prefix chloro.")
def ending_or_prefix(c):
    page(c, FULL, 3.3)
    c.text((1.0, 7.0), r"\strut ending", color="mutedtext")
    c.text((1.0, 3.0), r"\strut prefix", color="mutedtext")
    c.segment((0.3, 4.55), (13.2, 4.55), color="muted", width=0.6)
    for k, (kind, high, low, up, tail, front, rest) in enumerate(ROW):
        x = 3.1 + 2.95 * k
        if high:
            marked(c, high, (x, 7.0), bond=0.72, r=0.2, kinds=[kind])
            ending(c, (x, 5.15), up, tail, kind, "footnotesize")
        else:
            cross(c, x, 7.0, 0.22)
            c.text((x, 5.15), r"\strut never an ending", size="footnotesize", color="mutedtext")
        marked(c, low, (x, 2.75), bond=0.62, r=0.2, kinds=[kind])
        name = front + rest
        i, n = name.index(tail_of(front)), len(tail_of(front))
        words = rf"\strut {name[:i]}\textcolor[HTML]{{{KINDS[kind].colour[1:]}}}{{\textbf{{{name[i:i + n]}}}}}{name[i + n:]}"
        cut = words.replace(" acid", "")
        c.text((x, 0.72), cut, size="footnotesize", box=text_size(name.replace(" acid", ""), "footnotesize"))
        if "acid" in name:
            c.text((x, 0.32), r"\strut acid", size="footnotesize")
