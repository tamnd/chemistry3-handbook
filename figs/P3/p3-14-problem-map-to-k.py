"""P3, Chapter 14, fig:cou-problem-map-to-k. Two invented metals and carbon, and three cards of log K."""

from _p3_14 import (
    CARBON,
    FULL,
    GIBBS,
    GREY,
    UP,
    figure,
    gibbs,
    log_k,
    page,
    pl,
    tint,
    words,
)

H = 3.6
P, Q = "#B45309", "#86198F"
CARDS = ((1400, (14.15, 5.04, 9.1)), (600, (10.3, -13.7, 24.0)), (1000, (13.05, -0.53, 13.6)))


def line_p(t):
    return -300 + 0.15 * t


def line_q(t):
    return -600 + 0.19 * t


def constants(t):
    """log K for 1 mol of O2: carbon with the oxide of P, carbon with the oxide of Q, Q with the oxide of P."""
    carbon = gibbs("CO", t)
    return log_k(carbon - line_p(t), t), log_k(carbon - line_q(t), t), log_k(line_q(t) - line_p(t), t)


assert all(abs(a - b) < 0.06 for t, row in CARDS for a, b in zip(constants(t), row, strict=True))


@figure("p3-14-problem-map-to-k", size=(FULL, H), kind="graph",
        alt="Left, a map from 400 to 1600 K: the line of P rises from minus 240 to minus 60, the line of Q from minus 524 to minus 296, and carbon falls from minus 292 to minus 504. Carbon crosses Q near 1030 K. "
            "Right, three cards with bars of the logarithm of K for carbon with P-oxide, carbon with Q-oxide and Q with P-oxide. Card 1: 14, 5 and 9. Card 2: 10, minus 14 and 24. Card 3: 13, minus 0.5 and 14.")
def cards(c):
    page(c, FULL, H)
    f = pl.Frame(c, (400, 1600), (-600, 0), box=(1.4, 0.95, 5.1, 8.0))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(400, 1601, 400), yticks=range(-600, 1, 100), over=0.25)
    for g, colour, text, dy in ((line_p, P, "P", 0), (line_q, Q, "Q", 0), (lambda t: gibbs("CO", t), CARBON, "C", 0)):
        f.curve(g, 400, 1600, color=colour, width=2.0)
        end = f(1600, g(1600))
        words(c, (end[0] + 0.08, end[1] + dy), text, pos="right", colour=colour)
    zero, unit = 10.75, 0.082
    for k, (t, _) in enumerate(CARDS):
        y = 7.6 - 2.62 * k
        c.rounded_rect(6.7, y - 2.0, 13.4, y + 0.45, 0.12, color=GREY, fill=tint(GREY, 0.96), width=0.8)
        words(c, (6.85, y + 0.12), f"card {k + 1}", pos="right", colour=GREY)
        c.segment((zero, y - 1.85), (zero, y + 0.02), width=0.8)
        for j, (value, colour, text) in enumerate(zip(constants(t), (UP, GIBBS, Q), ("C with P-oxide", "C with Q-oxide", "Q with P-oxide"), strict=True)):
            yy = y - 0.4 - 0.55 * j
            x = zero + unit * value
            c.path([(zero, yy - 0.18), (x, yy - 0.18), (x, yy + 0.18), (zero, yy + 0.18)], closed=True, color=colour, fill=tint(colour, 0.5), width=0.8)
            words(c, (6.85, yy), text, pos="right", size="footnotesize")
            if k != 1 or j != 1:
                words(c, (max(x, zero) + 0.06, yy), f"${value:.1f}$", pos="right", size="footnotesize")
            else:
                words(c, (zero + 0.06, yy), f"${value:.1f}$", pos="right", size="footnotesize")
    words(c, (zero, 8.45), r"$\log K$")
