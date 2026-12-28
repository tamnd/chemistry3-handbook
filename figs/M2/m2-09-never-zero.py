"""Closer and closer to a share of nothing: the gain is steeper than the cost, and more so with each step."""

from _m2_vac import *

T = 1000


@figure("m2-09-never-zero", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Three small graphs of cost and gain at 1000 K. In the first one the share goes up to 10 in a million, and the two lines lie close together. In the second one it goes up to one in ten million, and at the end the gain is 1.4 times the cost. In the third one it goes up to one in a thousand million, and the gain is 1.8 times the cost.")
def closer(c):
    page(c, FULL, 2.2)
    for k, (top, word) in enumerate(((1e-5, "$10^{-5}$"), (1e-7, "$10^{-7}$"), (1e-9, "$10^{-9}$"))):
        x = 0.75 + 4.4 * k
        q = gain(top, T) / cost(top)
        at = plot(c, x, 1.0, 3.3, 3.5, (0, 1), (0, 1.9), [0, 1], [], xwords=["0", word])
        curve(c, at, lambda u: u, 0, 1, ROSE, 2.2)
        curve(c, at, lambda u: gain(u * top, T) / cost(top), 0, 1, TEAL, 2.2, 160)
        words(c, *at(0.5, 1.75), f"gain : cost = {q:.2f}" if k == 0 else f"gain : cost = {q:.1f}", colour=INK2)
        if k == 2:
            words(c, *at(0.62, 0.32), "cost", colour=ROSE)
            words(c, *at(0.27, 1.12), "gain", colour=TEAL)
        if k < 2:
            arrow(c, (x + 3.45, 2.7), (x + 4.05, 2.7), colour=GREY)
    note(c, 13.45, 0.2, "share of empty places, model for 1000 K")
