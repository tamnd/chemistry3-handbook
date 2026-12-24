"""F7, Chapter 4, fig:mtb-error-order. Two turns in both orders, and a turn and a mirror in both orders."""

from _f7 import page
from _f7_01 import cross, hook, letter
from _f7_04 import DARK, MIRROR, PAPER, SHADE, TURN

from chb.figlib import FULL, figure


def then(state, step):
    """A state is a turn and yes or no for turned over: first over about the upright line, then the turn."""
    turn, over = state
    return ((turn + step) % 360, over) if step else (-turn % 360, not over)


@figure("f7-04-error-order-does-not-count", size=(FULL, 2.7), kind="drawing",
        alt="Left, a round card with the letter F. Turned by 60 degrees and then by 120 degrees it stands on its head. In the other order it ends in the same way, with a green hook. Right, the same card. A quarter turn and then a mirror on the upright line leave the letter on its back in one way, and the mirror and then the quarter turn in another way, with a red cross.")
def orders(c):
    page(c, FULL, 2.7)
    ends = []
    for side, (x0, pair) in enumerate(((1.0, (60, 120)), (7.95, (90, 0)))):
        got = []
        for y, steps in ((5.35, pair), (2.75, pair[::-1])):
            state = (0, False)
            for k in range(3):
                at = (x0 + 2.25 * k, y)
                if k:
                    step = steps[k - 1]
                    state = then(state, step)
                    c.arrow((at[0] - 1.42, y), (at[0] - 0.83, y), color=TURN if step else MIRROR, width=1.3, dash="solid" if step else "dashed")
                    c.label((at[0] - 1.12, y + 0.35), f"{step}^\\circ" if step else r"\sigma", pos="center", color=TURN if step else MIRROR, size="small")
                if steps[k:k + 1] == (0,):
                    c.segment((at[0], y + 0.98), (at[0], y - 0.98), color=MIRROR, width=1.0, dash="dashed")
                c.circle(at, 0.72, color=DARK, fill=SHADE if state[1] else PAPER, width=1.1)
                letter(c, "F", at, 0.72, state[0], state[1], width=2.6)
            got.append(state)
        ends.append(got[0] == got[1])
        (hook if ends[-1] else cross)(c, (x0 + 4.5, 0.75), 0.24)
        c.text((x0 + 4.1, 0.75), "the same" if ends[-1] else "not the same", pos="left", size="small", tick=True)
        if side:
            c.segment((6.73, 0.4), (6.73, 6.4), color="light", width=0.8)
    assert ends == [True, False]
