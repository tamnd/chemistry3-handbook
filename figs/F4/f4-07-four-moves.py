"""F4, Chapter 7, fig:arr-four-moves. Four things that one pair can do, each with one arrow."""

from _f4_arrows import arrow, outer, put
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 3.35
ROWS = [("ammonia-and-proton", "lone pair", "new bond", 1.8, ()),
        ("tertiary-chloride-opens", "bond", "lone pair", 1.8, (1, 3, 4)),
        ("ethene-and-proton", "second line", "new bond", 1.6, (1, 2)),
        ("protonated-methanal-two-drawings", "lone pair", "second line", 1.25, (1,))]


@figure("f4-07-four-moves", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four rows with one curved arrow each. A lone pair of ammonia becomes a bond to a proton. The pair of a bond from carbon "
            "to chlorine becomes a lone pair of chlorine. The second line of a double bond in ethene becomes a bond to a proton. A "
            "lone pair of oxygen becomes the second line of a double bond, with the two-headed arrow between the two drawings.")
def four_moves(c):
    page(c, FULL, H)
    y = 8.35
    for i, (name, tail, head, high, letters) in enumerate(ROWS):
        m = molecules.mechanism(f"mechanisms/{name}.yaml")
        assert len(m.states[0].arrows) == 1 and outer(m.states[0].mol) == outer(m.states[1].mol)
        y -= high / 2
        c.text((0.3, y + 0.24), tail, pos="right", gap=0, color="ink")
        c.text((0.3, y - 0.26), r"$\rightarrow$ " + head, pos="right", gap=0, color="accent")
        put(c, m, 1, 3.6, y, bond=0.78, letters=letters)
        arrow(c, "resonance" if m.states[0].then == "<->" else "one-way", (7.75, y), 0.95)
        put(c, m, 2, 9.35, y, bond=0.78, letters=letters)
        y -= high / 2 + 0.22
        if i < 3:
            c.segment((0.2, y), (13.2, y), color="light", width=0.6)
        y -= 0.22
