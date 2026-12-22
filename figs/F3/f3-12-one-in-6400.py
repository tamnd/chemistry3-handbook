"""F3, Chapter 12, fig:awt-one-in-6400. A field of 6400 small squares, one for each hydrogen atom; one of them is heavy."""

from _f3_12 import HEAVY, share, tint

from chb.figlib import FULL, figure

COLS, ROWS, S = 128, 50, 0.1
assert COLS * ROWS == 6400 and round(1 / share(0), -2) == 6400


@figure("f3-12-one-in-6400", size=(FULL, 2.4), kind="particles",
        alt="A field of 128 by 50 tiny squares, 6400 in all. Each stands for one hydrogen atom of the sea. A single square is "
            "coloured, with an arrow and the words one heavy atom.")
def one_in_6400(c):
    w, h = COLS * S, ROWS * S
    c.polygon([(0, 0), (w, 0), (w, h), (0, h)], fill=tint("ink", 0.93), color="muted", width=0.3)
    for k in range(1, COLS):
        c.segment((k * S, 0), (k * S, h), color="muted", width=0.18)
    for k in range(1, ROWS):
        c.segment((0, k * S), (w, k * S), color="muted", width=0.18)
    i, j = 74, 31
    c.polygon([(i * S, j * S), (i * S + S, j * S), (i * S + S, j * S + S), (i * S, j * S + S)], fill=HEAVY, color=HEAVY, width=0.6)
    c.text((i * S + 0.6, h + 0.45), "one heavy hydrogen atom", pos="right", gap=0, color=HEAVY)
    c.arrow((i * S + 0.5, h + 0.45), (i * S + 0.05, j * S + S + 0.04), color=HEAVY, width=1.0)
    c.text((0, h + 0.45), "6399 light ones", pos="right", gap=0)
