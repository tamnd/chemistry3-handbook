"""B3, Chapter 7, fig:rnp-two-ions. Two magnesium ions at the phosphate that is attacked: when a chain grows and in the second step of splicing. A plan, not a structure."""

from _b3 import EDGE, GREY, RNA, page, tint
from _b3_01 import lines, panel, words
from _b3_07 import BRANCH, INKS, INTRON, atom, bond, curl, phosphate
from chb.figlib import FULL, figure


@figure("b3-07-two-magnesiums-again", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Two panels with the same plan. An oxygen atom comes from the left to a phosphorus atom, and a group leaves at the right. One magnesium ion touches the oxygen that comes, the other one the oxygen that leaves, and both touch the phosphate. On the left two phosphates leave, on the right the end of the intron.")
def two_magnesiums_again(c):
    page(c, FULL, 3.1)
    for k, (title, a, ia, b, ib, d, idd) in enumerate((("a chain grows by one letter", ("end of", "the chain"), RNA, ("", ""), GREY, "new letter", RNA),
                                                       ("the second step", ("end of", "exon 1"), INKS["exon 1"], ("end of", "intron"), INTRON, "exon 2", INKS["exon 2"]))):
        x0 = 0.06 + 6.74 * k
        panel(c, x0, 0.15, x0 + 6.6, 7.7, GREY, 0.97)
        words(c, x0 + 3.3, 7.3, title)
        y, xa, xp, xb = 4.6, x0 + 2.05, x0 + 3.2, x0 + 4.35
        for u, v in ((xa, 3.05), (xb, 3.05)):
            c.segment((u + (0.1 if u < xp else -0.1), v), (u, y), color="#4D7C0F", width=1.0, dash="dashed")
            c.segment((u, v), (xp, y - 0.95), color="#4D7C0F", width=1.0, dash="dashed")
        bond(c, (xp, y), (xb, y))
        bond(c, (xp, y), (xp, y + 1.2))
        bond(c, (xp, y), (xp, y - 0.95))
        atom(c, xp, y - 0.95, "$O^-$", r=0.2)
        c.rounded_rect(x0 + 0.15, y - 0.55, x0 + 1.55, y + 0.55, 0.14, fill=tint(ia, 0.85), color=ia, width=1.1)
        lines(c, x0 + 0.85, y + 0.21, a)
        bond(c, (x0 + 1.55, y), (xa, y))
        c.rounded_rect(xp - 1.0, y + 1.2, xp + 1.0, y + 1.95, 0.14, fill=tint(idd, 0.85), color=idd, width=1.1)
        words(c, xp, y + 1.57, d)
        if k:
            c.rounded_rect(x0 + 4.95, y - 0.55, x0 + 6.4, y + 0.55, 0.14, fill=tint(ib, 0.85), color=ib, width=1.1)
            lines(c, x0 + 5.68, y + 0.21, b)
            bond(c, (xb, y), (x0 + 4.95, y))
        else:
            bond(c, (xb, y), (x0 + 6.15, y))
            phosphate(c, x0 + 5.05, y)
            phosphate(c, x0 + 6.05, y)
            atom(c, x0 + 5.55, y, "O")
        phosphate(c, xp, y)
        atom(c, xa, y, "O", BRANCH)
        atom(c, xb, y, "O")
        curl(c, (xa + 0.08, y + 0.22), (xp - 0.26, y + 0.12), -0.3)
        for u in (xa, xb):
            c.circle((u, 3.0), 0.42, fill="#A3C76B", color="#4D7C0F", width=1.0)
            words(c, u, 3.0, "Mg")
        words(c, xp, 1.9, "two ions, about 4 \u00c5 apart", colour="mutedtext")
        words(c, x0 + 3.3, 0.85, ("two phosphates leave as one piece", "the intron leaves")[k])
