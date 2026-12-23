"""O1, Chapter 4, fig:psh-new-reaction. A problem: two molecules that open or close a ring, with their arrows and no product."""

from _o1_04 import page, state, step, tint, way, words

from chb.figlib import FULL, figure

H = 2.9


@figure("o1-04-problem-new-reaction", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows with a covered product. A: an ion with an oxygen atom that has a minus sign, two carbon "
            "atoms and a chlorine atom. One arrow goes from oxygen to the carbon atom that has chlorine, one from "
            "the line between carbon and chlorine to chlorine. B: a ring of oxygen and two carbon atoms. Oxygen "
            "has a hydrogen atom and a plus sign, and one carbon atom has two more carbon groups. One arrow goes "
            "from the line between this carbon atom and oxygen to oxygen.")
def problem_new_reaction(c):
    page(c, FULL, H)
    c.segment((0.2, 3.65), (13.2, 3.65), color="light", width=0.8)
    for t, name, y, letters in (("A", "chloroethanolate-closes", 5.4, (2, 3)), ("B", "protonated-dimethyloxirane-opens", 1.75, (2, 3))):
        words(c, 0.45, y + 1.35, t, "accent")
        d, _ = state(c, step(name), 1, 1.6, y, bond=1.2, letters=letters)
        x = way(c, 6.4, y)
        c.rounded_rect(x + 0.5, y - 1.15, 12.9, y + 1.15, 0.1, fill=tint("#6B7280", 0.75), color="muted", width=0.8)
        words(c, (x + 13.4) / 2, y, "?")
