"""O1, Chapter 4, fig:psh-three-heads. The three kinds of place where an arrow can end."""

from _o1_04 import page, state, step, words

from chb.figlib import FULL, figure

H = 1.75
ROW = [("chloride-and-tertiary-cation", (), ["an atom with", "an empty place"]),
       ("hydroxide-and-chloromethane", (3,), ["an atom whose", "old bond goes"]),
       ("protonated-methanal-two-drawings", (1,), ["the place between two", "atoms that have a bond"])]


@figure("o1-04-three-heads", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three heads of arrows. First: from a chloride ion to a carbon atom with a plus sign. Second: from a hydroxide ion to the "
            "carbon atom of chloromethane, while a second arrow takes the pair of the bond to chlorine away. Third: from a lone "
            "pair of oxygen to the place between oxygen and the carbon atom with a plus sign.")
def three_heads(c):
    page(c, FULL, H)
    for (name, letters, say), x, b in zip(ROW, (0.35, 4.9, 10.2), (0.85, 0.85, 1.1), strict=True):
        d, _ = state(c, step(name), 1, x, 2.95, bond=b, letters=letters)
        for k, t in enumerate(say):
            words(c, (d.box[0] + d.box[2]) / 2, 0.95 - 0.45 * k, t)
    for x in (4.4, 9.5):
        c.segment((x, 0.3), (x, 4.2), color="light", width=0.8)
