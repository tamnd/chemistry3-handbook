"""O1, Chapter 4, fig:psh-carbon-or-proton. One base and two places: a proton and a carbon atom."""

from _o1_04 import page, state, step, way, words

from chb.figlib import FULL, figure

H = 2.65


@figure("o1-04-carbon-or-proton", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. In the first the hydroxide ion gives a pair to the hydrogen atom of ethanoic acid, and water and the "
            "ethanoate ion are formed. In the second it gives a pair to the carbon atom of chloromethane, and methanol and a "
            "chloride ion are formed. Each row has two arrows.")
def carbon_or_proton(c):
    page(c, FULL, H)
    for name, y, say, letters in (("ethanoic-acid-hydroxide", 4.75, "to a proton", (1,)), ("hydroxide-and-chloromethane", 1.35, "to a carbon atom", (3,))):
        m = step(name)
        d, _ = state(c, m, 1, 0.4, y, bond=0.92, letters=letters)
        x = way(c, d.box[2] + 0.35, y)
        state(c, m, 2, x + 0.35, y, bond=0.92, letters=letters)
        words(c, 0.4, y + 1.35, say, "mutedtext", "right")
    c.segment((0.2, 3.15), (13.2, 3.15), color="light", width=0.8)
