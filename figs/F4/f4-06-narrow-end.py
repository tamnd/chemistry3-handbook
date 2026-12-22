"""F4, Chapter 6, fig:dep-narrow. The narrow end of a wedge is at the carbon that the wedge speaks about."""

from _f4_06 import BAD, GOOD, bond, clear, group, hand, page, polar

from chb.figlib import WIDE, figure


@figure("f4-06-narrow-end", size=(WIDE, 1.75), aspect="auto", kind="drawing",
        alt="Two drawings of one carbon. At the left the narrow end of the wedge is at the carbon and the wide end at NH2, with "
            "the words: NH2 is near you. At the right the wide end is at the carbon, with the words: who is near you?")
def narrow_end(c):
    page(c, WIDE, 1.75)
    hand(c, (2.8, 2.65), {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (270, "w")}, want="L", size=1.05)
    o = (8.0, 2.65)
    for name, a in (("CH3", 150), ("COOH", 30), ("NH2", 270)):
        end = polar(a, 1.05) + o
        box = group(c, end, name, "left" if a == 150 else "right")
        near = end - clear(end, o, box) * polar(a)
        bond(c, near if a == 270 else o, o if a == 270 else near, "w" if a == 270 else "-", color=BAD if a == 270 else "ink")
    c.text((2.8, 0.6), "the N is nearer than the page", color=GOOD)
    c.text((8.0, 0.6), "what is near you here?", color=BAD)
