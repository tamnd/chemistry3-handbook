"""F2, Chapter 1, fig:rsk-how-far. Three changes at the cooker, and what can still happen after each. The still picture of how-far-from-the-pan."""

from _f2_01 import CALM, CLOTH, HOT, STEEL, gas, pan, person, stove, tint, towel, words

from chb.figlib import FULL, figure

CAN = ("the pan is pulled down", "the frying oil spits at the child", "the oil gets too hot and burns", "the towel catches fire", "somebody touches the hot pan")
STEPS = (("now", -1, True, 0.75, (1, 1, 1, 1, 1)), ("handle in", 0, True, 0.75, (0, 1, 1, 1, 1)), ("child away", 0, True, None, (0, 0, 1, 1, 1)),
         ("heat off", 0, False, None, (0, 0, 0, 0, 1)))


@figure("f2-01-how-far-from-the-pan", size=(FULL, 3.2), panels=1, kind="drawing",
        alt="Four pictures of one cooker with a table under them. Now: the handle sticks out, a child stands at the pan and the flame is on, and all "
            "five things of the list can happen. With the handle turned in, four are left. With the child led away, three are left. With the heat off, "
            "one is left: somebody touches the hot pan.")
def how_far(c):
    c.view(0, 13.4, 0, 8.1)
    x0, w = 4.6, 2.2
    for k, (name, side, on, child, marks) in enumerate(STEPS):
        a = x0 + k * w
        stove(c, a + 0.85, a + 2.05, 4.3, 5.75, on=False)
        c.segment((a, 4.3), (a + 2.1, 4.3), width=0.8)
        gas(c, a + 1.4, 5.75, 0.8, n=4, on=on)
        pan(c, a + 1.4, 6.08, w=1.0, h=0.32, side=side, handle=0.75)
        c.segment((a + 1.55, 7.35), (a + 2.1, 7.35), width=1.2, color=STEEL)
        towel(c, a + 1.85, 7.35, 0.4, 0.95)
        if child:
            person(c, a + 0.38, 4.3, 1.6, cloth=CLOTH[2], arms=[[(0.1, 0.7), (0.14, 0.9), (0.13, 1.1)], [(-0.12, 0.7), (-0.17, 0.55), (-0.13, 0.42)]], head=0.13)
        words(c, a + 1.1, 7.85, name, size="small", color="ink" if not k else CALM)
        for i, m in enumerate(marks):
            y = 3.55 - 0.62 * i
            c.circle((a + 1.1, y), 0.17 if m else 0.05, fill=HOT if m else tint("muted", 0.3), color=None)
        words(c, a + 1.1, 0.3, str(sum(marks)), size="small")
    for i, line in enumerate(CAN):
        words(c, 0.05, 3.55 - 0.62 * i, line, size="small", pos="right")
        c.segment((0, 3.24 - 0.62 * i), (13.4, 3.24 - 0.62 * i), color="light", width=0.5)
    words(c, 0.05, 0.3, "things that can happen", size="small", pos="right")
