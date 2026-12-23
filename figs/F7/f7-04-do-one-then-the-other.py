"""F7, Chapter 4, fig:mtb-do-two. The triangle of card after a turn and a mirror, in both orders."""

from _f7 import page
from _f7_04 import TEX, card, colour, moved, then

from chb.figlib import FULL, figure


@figure("f7-04-do-one-then-the-other", size=(FULL, 2.9), kind="drawing",
        alt="Two rows with three triangles each, with the places 1 on the right, 2 at the upper left and 3 at the lower left. Above: a b c; after the turn by one third c a b; after the mirror through place 1 the back with c b a. This is the mirror through place 2. Below: a b c; after the mirror a c b; after the turn b a c. This is the mirror through place 3.")
def two(c):
    page(c, FULL, 2.9)
    for y, first, second in ((5.5, "C3", "s1"), (1.85, "s1", "C3")):
        states, over = ["abc"], [False]
        for name in (first, second):
            states.append(moved(states[-1], name))
            over.append(over[-1] != (name[0] == "s"))
        assert states[-1] == moved("abc", then(second, first))
        for k in range(3):
            card(c, (1.75 + 4.55 * k, y), states[k], 1.15, over[k], places=True)
        for k, name in enumerate((first, second)):
            c.arrow((3.45 + 4.55 * k, y), (4.75 + 4.55 * k, y), color=colour(name), width=1.4, dash="dashed" if name[0] == "s" else "solid")
            c.label((4.1 + 4.55 * k, y + 0.35), TEX[name], pos="center", color=colour(name))
        c.label((1.75 + 4.55, y - 1.5), rf"{TEX[second]}\,{TEX[first]} = {TEX[then(second, first)]}", pos="center")
