"""F4, Chapter 9, fig:grp-winner-number. Two ways to number 5-chlorohex-3-en-2-ol."""

from _f4_chain import numbers
from _f4_groups import GREY, KINDS, cross, has, hook, marked, page
from _f4_tags import STRUT

from chb.figlib import FULL, figure, molecules

# atoms: 1 CH3, 2 the C with OH, 3 its O, 4 and 5 the C=C, 6 the C with Cl, 7 CH3, 8 Cl
MOL = has(molecules.structure("structures/5-chlorohex-3-en-2-ol.yaml"), "alcohol", "halogen", "double")
CHAIN = [1, 2, 4, 5, 6, 7]


@figure("f4-09-number-goes-to-the-winner", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="The skeleton of 5-chlorohex-3-en-2-ol twice. On the left the numbers begin at the end near the OH: OH at 2, "
            "double bond at 3, chlorine at 5, with a hook. On the right they begin at the end near the chlorine: chlorine at "
            "2, OH at 5, with a cross.")
def number_goes_to_the_winner(c):
    page(c, FULL, 2.0)
    for x, chain, mark, first, second in ((3.4, CHAIN, hook, "OH at 2, Cl at 5", "5-chlorohex-3-en-2-ol"), (10.0, CHAIN[::-1], cross, "OH at 5, Cl at 2", "the winner has the high number")):
        d = marked(c, MOL, (x, 3.4), bond=0.98, r=0.25, kinds=["alcohol", "halogen"])
        numbers(c, d, chain, "#0F6868", gap=0.34)
        c.text((x, 1.15), STRUT + first)
        mark(c, x - 1.85, 1.15)
        c.text((x, 0.55), STRUT + second, size="footnotesize", color="mutedtext")
