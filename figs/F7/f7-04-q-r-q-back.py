"""F7, Chapter 4, fig:mtb-qrq. Turn back, mirror through place 1, turn forward: the mirror through place 2."""

from _f7 import page
from _f7_04 import back, card, colour, moved, then

from chb.figlib import FULL, figure

STEPS = ("C3^2", "s1", "C3")
NAME = ("C_3^{-1}", r"\sigma_1", "C_3")


@figure("f7-04-q-r-q-back", size=(FULL, 2.35), kind="drawing",
        alt="Four triangles of card in a row. The start has a at place 1, b at place 2 and c at place 3. After the turn back they are b, c, a. After the mirror through place 1 one sees the back with b, a, c. After the turn forward they are c, b, a. One long arrow under them leads from the start to the end and has the name sigma 2.")
def back_and_forth(c):
    page(c, FULL, 2.35)
    assert back("C3") == "C3^2"
    state, over, y = "abc", False, 3.95
    x = [1.45 + 3.45 * k for k in range(4)]
    for k in range(4):
        if k:
            name = STEPS[k - 1]
            state, over = moved(state, name), over != (name[0] == "s")
            c.arrow((x[k] - 1.85, y), (x[k] - 0.9, y), color=colour(name), width=1.4, dash="dashed" if name[0] == "s" else "solid")
            c.label((x[k] - 1.4, y + 0.42), NAME[k - 1], pos="center", color=colour(name))
        card(c, (x[k], y), state, 1.05, over, places=True)
    assert then("C3", then("s1", "C3^2")) == "s2" and state == moved("abc", "s2")
    c.path([(x[0], 2.35), (x[0], 1.25), (x[3], 1.25), (x[3], 2.35)], color=colour("s2"), width=1.4, dash="dashed", arrow="->")
    c.label(((x[0] + x[3]) / 2, 0.75), r"C_3\,\sigma_1\,C_3^{-1} = \sigma_2", pos="center")
