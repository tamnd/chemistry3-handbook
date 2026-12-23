"""Q1, Chapter 8, fig:hli-error-correlation-is-the-push. The push and the energy of correlation at one scale."""

from _q1_08 import EH, INK, MANY, MOST, PUSH, SQUARE, frame, page, text, tint

from chb.figlib import figure

H = 1.9
AVERAGE = -2.86168 * EH                                           # the best product
PAIR = 0.94582 * EH


@figure("q1-08-error-correlation-is-the-push", size=(MOST, H), kind="graph",
        alt="Two bars on one scale from 0 to 30 electronvolts. The push between the electrons is 25.7. The energy of correlation is 1.14, a bar that is more than twenty times shorter.")
def bars(c):
    page(c, MOST, H)
    f = frame(c, (0, 30), (0, 2), (2.9, 0.95, 10.9, 4.3))
    c.path([f(0, 0), f(30, 0) + (0.3, 0)], color=INK, width=0.6, arrow="->")
    for t in (0, 5, 10, 15, 20, 25, 30):
        c.path([f(t, 0), f(t, 2)], color="light", width=0.4)
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    text(c, *(f(30, 0) + (0.3, 0)), "eV", INK, "right", gap=3)
    assert round(PAIR, 1) == 25.7 and round(AVERAGE - MANY, 2) == 1.14
    for y, v, col, words, form in ((1.45, PAIR, PUSH, "push", "25.7"), (0.55, AVERAGE - MANY, SQUARE, "correlation", "1.14")):
        c.path([f(0, y - 0.28), f(v, y - 0.28), f(v, y + 0.28), f(0, y + 0.28)], closed=True, color=col, width=0.7, fill=tint(col, 0.35))
        text(c, *f(0, y), words, INK, "left", gap=5)
        text(c, *f(v, y), form, INK, "right", gap=4)
