"""P6, Chapter 8, fig:qui-stiff-light. A stiff spring and a light atom make a high step."""

from _p6_08 import FACTOR, FULL, GREY, MANY, SMALL, STORE, WAY, ball, page, rungs, spring, words

from chb.figlib import figure

CASES = (
    ("soft spring, heavy atom", 0.42, MANY, 9, 0.11, 0.9, "lead"),
    ("stiff spring, heavy atom", 0.42, WAY, 9, 0.16, 2.0, ""),
    ("soft spring, light atom", 0.2, MANY, 9, 0.11, 0.9, ""),
    ("stiff spring, light atom", 0.2, WAY, 9, 0.16, 2.0, "diamond"),
)


@figure("p6-08-stiff-and-light", size=(FULL, 2.8), kind="drawing",
        alt="Four panels, each with an atom on a spring and its ladder. Soft spring and heavy atom: narrow steps, like lead. A stiff spring "
        "or a light atom makes the steps wider. Stiff spring and light atom: the widest steps, like diamond.")
def f(c):
    page(c, FULL, 2.8)
    for i, (name, r, color, turns, high, width, like) in enumerate(CASES):
        x = 1.75 + 3.33 * i
        root = (4 if color == WAY else 1) / (4 if r > 0.3 else 1)  # stiffness four times, mass four times
        step = 0.62 * root**0.5
        c.segment((x - 1.35, 5.5), (x - 1.35, 6.5), width=2.0)
        spring(c, (x - 1.35, 6.0), (x + 0.35, 6.0), turns=turns if color == WAY else 5, high=high, color=color, width=width)
        ball(c, x + 0.35 + r, 6.0, r=r, color=STORE)
        n = int(2.6 / step) + 1
        rungs(c, x - 0.8, x + 0.8, 1.9, step, range(n), color=FACTOR, width=1.6)
        words(c, x, 1.35, name.split(", ")[0], size=SMALL, color=color)
        words(c, x, 0.95, name.split(", ")[1], size=SMALL, color=STORE)
        if like:
            words(c, x, 0.4, like)
        if i:
            c.segment((x - 1.66, 0.3), (x - 1.66, 6.7), color=GREY, width=0.4)
