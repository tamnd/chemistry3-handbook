"""B1, Chapter 12, fig:dna-parts. A unit of DNA: phosphate, sugar and adenine, with the numbers of the atoms of the sugar."""

from _b1 import DNA, page, tint
from _b1_12 import GREY, SECOND, WET, base, group, heading, hung, line, say, sugar
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.95


@figure("b1-12-nucleotide-parts", size=(FULL, H), kind="structure",
        alt="A nucleotide in three tinted fields. Left: a phosphorus atom with four oxygen atoms, one of them with a double bond and one with a minus sign. Middle: a ring of four carbon atoms and one oxygen atom, with the numbers 1 to 5 with a mark, carbon 5 above the ring. Right: adenine, a ring of six atoms and a ring of five side by side, with an NH2 group. Grey dashed lines show where the chain goes on.")
def f(c):
    page(c, FULL, H)
    for x0, x1, ink, name, work in ((0.7, 3.75, WET, "phosphate", "the charge"), (3.9, 7.3, SECOND, "sugar", "the joint"), (7.45, 12.4, DNA, "base", "flat")):
        c.rounded_rect(x0, 1.2, x1, 6.75, 0.15, color=None, fill=tint(ink, 0.93), layer=FILL)
        heading(c, (x0 + x1) / 2, 7.05, name, ink)
        say(c, (x0 + x1) / 2, 0.8, work, GREY)
    s = sugar(c, 5.75, 3.3, 1.15, three="O", numbers=True, colour=SECOND)
    line(c, s["lowC3"], s["lowC3"] - (0, 0.75), 0.17, 0, GREY, 0.9, "dashed")
    p, o = (2.25, s["C5"][1] - 0.35), (3.5, s["C5"][1] + 0.35)
    line(c, s["C5"], o, 0, 0.17)
    line(c, o, p, 0.17, 0.17)
    for d, letters, charge in (((0, 1.0), "O", ""), ((0, -1.0), "O", "-"), ((-1.0, 0), "O", "")):
        q = (p[0] + d[0], p[1] + d[1])
        if d[1] == 1.0:
            for e in (-0.05, 0.05):
                line(c, (p[0] + e, p[1]), (q[0] + e, q[1]), 0.18, 0.18)
        else:
            line(c, p, q, 0.18, 0.18)
        group(c, q, letters, charge=charge)
    line(c, (p[0] - 1.0, p[1]), (p[0] - 1.75, p[1]), 0.17, 0, GREY, 0.9, "dashed")
    group(c, p, "P")
    group(c, o, "O")
    base(c, "A", hung("A", s["C1"], 42, 0.66), fill=tint(DNA, 0.82), sugar=True)
    say(c, 9.92, 1.65, "adenine", DNA)
