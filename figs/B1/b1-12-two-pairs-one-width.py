"""B1, Chapter 12, fig:dna-two-pairs. A with T and G with C in one frame, with their hydrogen bonds."""

from _b1 import DNA, page, tint
from _b1_12 import GREY, SECOND, base, dots, frame, protons, say
from chb.figlib import FULL, figure

H, S = 2.65, 0.5
LINKS = {"A": (("A", "N6", "T", "O4"), ("T", "N3", "A", "N1")), "G": (("C", "N4", "G", "O6"), ("G", "N1", "C", "N3"), ("G", "N2", "C", "O2"))}
NAMES = {"A": "adenine", "G": "guanine", "C": "cytosine", "T": "thymine"}


@figure("b1-12-two-pairs-one-width", size=(FULL, H), kind="structure",
        alt="Two pairs of flat bases side by side. Left, adenine and thymine with two dotted hydrogen bonds. Right, guanine and cytosine with three. In each pair the bonds to the sugars end on two upright dashed lines that have the same distance in both pairs, 10.7 angstroms.")
def f(c):
    page(c, FULL, H)
    for x, a, b in ((3.3, "A", "T"), (10.15, "G", "C")):
        o = (x, 3.55)
        left, right = frame(o, S), frame(o, S, True)
        at = {a: base(c, a, left, fill=tint(DNA, 0.82), hydrogens=True), b: base(c, b, right, fill=tint(SECOND, 0.75), hydrogens=True)}
        for giver, n, taker, m in LINKS[a]:
            dots(c, protons(giver, n, at[giver])[0], at[taker][m])
        for base_, u in ((a, -1), (b, 1)):
            q = at[base_]["C1'"]
            c.circle(q, 0.07, color=None, fill="ink")
            c.segment((q[0], 1.35), (q[0], 4.35), color=GREY, width=0.7, dash="dashed")
            say(c, q[0] - 0.1 * u, 1.85, "sugar", GREY, "right" if u < 0 else "left")
        p, q = at[a]["C1'"], at[b]["C1'"]
        c.path([(p[0], 1.2), (q[0], 1.2)], color="ink", width=0.8, arrow="<->")
        say(c, x, 0.8, "10.7 \\AA{} from sugar to sugar")
        say(c, x - 1.6, 6.2, NAMES[a], DNA)
        say(c, x + 1.6, 6.2, NAMES[b], DNA)
        say(c, x, 5.5, "two bonds" if a == "A" else "three bonds", "#0E7490")
