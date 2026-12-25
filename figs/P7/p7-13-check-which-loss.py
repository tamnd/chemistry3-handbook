"""P7, Chapter 13, fig:pwr-check-which-loss. One change in each of three pictures."""

from _p7_13 import CEILING, STRUT, THREE, curve, graph, page

from chb.figlib import FULL, figure

U1, B, R = THREE
PANELS = (("P", (U1, B, R + 0.085), CEILING), ("Q", (U1 - B, B, R), CEILING), ("R", (U1, B, R), 1.5))


@figure("p7-13-check-which-loss", size=(FULL, 2.5), kind="graph",
        alt="Three small graphs of voltage against current, each with the same grey line and one dark line. P: both lines begin together, and the dark one falls more steeply all the way. Q: the dark line has the same shape and lies lower by the same "
            "amount everywhere. R: both lines run together up to the middle, and then the dark one plunges.")
def which(c):
    page(c, FULL, 2.5)
    for k, (name, numbers, top) in enumerate(PANELS):
        x = 0.9 + 4.35 * k
        f = graph(c, (0, 2.2), (0.35, 1.0), (x, 1.0, x + 3.4, 5.0), (), (), "", "", grid=False)
        for n, q, colour, w in ((THREE, CEILING, "muted", 1.2), (numbers, top, "ink", 2.0)):
            js = [0.012 + 0.004 * i for i in range(530)]
            c.curve([f(j, curve(j, n, q)) for j in js if j < q and curve(j, n, q) > 0.4], color=colour, width=w)
        c.text((x + 1.7, 5.7), STRUT + r"\textbf{" + name + "}")
        c.text((x + 1.7, 0.6), STRUT + "current")
    c.text((0.55, 3.0), STRUT + r"\rotatebox{90}{voltage}")
