"""B3, Chapter 9, fig:rbs-amine-attacks. The arrows of the new bond: the amino group in A attacks the ester carbon in P."""

from _b3 import EDGE, GREY, page, tint
from _b3_01 import lines, panel, words
from _b3_07 import BRANCH, atom, bond, curl
from _b3_09 import ONE, TWO
from chb.figlib import FULL, figure


def tag(c, x, y, w, rows, colour):
    h = 0.42 * len(rows) + 0.2
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, fill=tint(colour, 0.85), color=colour, width=1.1)
    lines(c, x, y + 0.21 * (len(rows) - 1), rows, colour=colour)


def double(c, p, q):
    d = 0.055
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = (dx * dx + dy * dy) ** 0.5
    for k in (-1, 1):
        a, b = -dy / n * d * k, dx / n * d * k
        bond(c, (p[0] + a, p[1] + b), (q[0] + a, q[1] + b))


def left_side(c, x0, joined, oxide):
    """The transfer RNA in P with the end of the chain. joined: the chain still hangs on it."""
    o, k = (x0 + 1.05, 2.55), (x0 + 1.35, 3.75)
    tag(c, x0 + 1.05, 1.35, 1.75, ["transfer", "RNA in P"], ONE)
    bond(c, (o[0], 1.95), o)
    if joined:
        bond(c, o, k)
        bond(c, k, (k[0] - 0.35, 5.0))
        q = (x0 + 0.5, 4.2)
        bond(c, k, q) if oxide else double(c, k, q)
        atom(c, *q, "O")
        if oxide:
            words(c, q[0] + 0.02, q[1] + 0.32, "\u2212", colour=BRANCH)
        tag(c, x0 + 1.0, 5.3, 1.3, ["chain"], GREY)
        atom(c, *o, "O")
    else:
        atom(c, o[0] + 0.12, o[1], "OH")
    return o, k


def right_side(c, x0, n, name):
    """The amino acid in A, with its nitrogen at n."""
    o, k, a = (x0 + 3.25, 2.55), (x0 + 3.25, 3.6), (x0 + 3.05, 4.65)
    tag(c, x0 + 3.25, 1.35, 1.75, ["transfer", "RNA in A"], TWO)
    bond(c, (o[0], 1.95), o)
    bond(c, o, k)
    double(c, k, (x0 + 3.95, 3.95))
    bond(c, k, a)
    bond(c, a, (x0 + 3.45, 5.5))
    bond(c, a, n)
    atom(c, *o, "O")
    atom(c, x0 + 3.97, 3.96, "O")
    words(c, x0 + 3.5, 5.62, "R", colour=TWO)
    c.circle(n, 0.2, fill="white", color=None)
    words(c, *n, name, colour=TWO)


@figure("b3-09-amine-attacks", size=(FULL, 3.4), aspect="auto", kind="mechanism",
        alt="Three panels. First the nitrogen of the amino acid in place A attacks the carbon of the ester in place P. Then the carbon has four bonds and one oxygen has a minus sign. At last the chain hangs on the amino acid in place A, and the transfer RNA in place P ends in OH.")
def amine(c):
    page(c, FULL, 3.4)
    heads = ("the attack", "in between", "after")
    feet = (["N gives a pair of", "electrons to C"], ["C has four bonds,", "one is too weak"], ["the chain hangs", "in place A"])
    for j in range(3):
        x0 = 0.06 + 4.47 * j
        panel(c, x0, 0.1, x0 + 4.36, 8.5, GREY, 0.97)
        words(c, x0 + 2.18, 8.1, heads[j])
        lines(c, x0 + 2.18, 7.2, feet[j], colour="mutedtext")
        if j == 0:
            o, k = left_side(c, x0, True, False)
            n = (x0 + 2.35, 4.75)
            right_side(c, x0, n, "$\\mathrm{H_2N}$")
            curl(c, (n[0] - 0.12, n[1] - 0.28), (k[0] + 0.16, k[1] + 0.08), -0.18)
            curl(c, (k[0] - 0.35, k[1] + 0.36), (x0 + 0.62, 4.42), 0.22)
        elif j == 1:
            o, k = left_side(c, x0, True, True)
            n = (x0 + 2.3, 4.3)
            bond(c, k, n)
            right_side(c, x0, n, "NH")
            curl(c, (x0 + 0.42, 4.0), ((x0 + 0.5 + k[0]) / 2 - 0.02, 3.86), -0.3)
            curl(c, (k[0] - 0.05, 3.2), (o[0] + 0.22, o[1] + 0.05), -0.32)
        else:
            left_side(c, x0, False, False)
            k, n = (x0 + 1.6, 4.65), (x0 + 2.35, 4.2)
            bond(c, k, n)
            double(c, k, (x0 + 1.6, 3.85))
            bond(c, k, (x0 + 1.0, 5.1))
            right_side(c, x0, n, "NH")
            atom(c, x0 + 1.6, 3.75, "O")
            tag(c, x0 + 0.95, 5.35, 1.3, ["chain"], GREY)
    _ = EDGE
