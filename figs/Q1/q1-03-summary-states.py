"""Q1, Chapter 3, fig:ope-summary-states. A state in the middle and the four things that one does with it."""

from _q1_03 import FULL, INK, KINETIC, MINUS, REAL, SQUARE, TOTAL, cloud, graph, hand, hard, line, math, page, psi, swing, text, tint, wave

from chb.figlib import FILL, figure

H = 3.58
CARDS = (("send it through an operator", MINUS, 0.1, 4.97), ("take an average", SQUARE, 9.06, 4.97), ("split it into shares", REAL, 0.1, 0.12), ("let the time run", TOTAL, 9.06, 0.12))
STATE = lambda x: (psi(1, x) + psi(2, x)) / math.sqrt(2)


@figure("q1-03-summary-states", size=(FULL, H), kind="drawing",
        alt="In the middle a box with a state, a sum of two levels. Four arrows lead to four cards. Operator: a small machine that makes a function from a function. Average: a cloud with a mark under it. Shares: two levels, one half "
            "each. Time: two hands, and the cloud goes from left to right.")
def summary(c):
    page(c, FULL, H)
    hard(c, 5.35, 8.1, 3.3, 6.0, w=0.14)
    line(c, 5.35, 8.1, 4.0)
    wave(c, graph(STATE, 5.35, 8.1, 4.0, 0.88), 4.0)
    text(c, 6.73, 6.4, r"a state $\psi$", INK, size="normalsize")
    for a, b in (((5.05, 5.75), (4.5, 6.2)), ((8.4, 5.75), (8.95, 6.2)), ((5.05, 3.45), (4.5, 3.0)), ((8.4, 3.45), (8.95, 3.0))):
        c.arrow(a, b, color=INK, width=1.5)
    for i, (name, col, x0, y0) in enumerate(CARDS):
        x1, y1 = x0 + 4.28, y0 + 4.0
        m = (x0 + x1) / 2
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, fill=tint(col, 0.96), width=1.1, layer=FILL)
        text(c, m, y1 - 0.35, name, col)
        if i == 0:
            b = y0 + 2.1
            for a, g in ((x0 + 0.2, lambda u: math.sin(math.pi * u)), (x1 - 1.35, lambda u: math.cos(math.pi * u))):
                line(c, a, a + 1.15, b)
                wave(c, graph(g, a, a + 1.15, b, 0.75), b)
            c.rounded_rect(m - 0.42, b - 0.42, m + 0.42, b + 0.42, 0.08, color=INK, fill="white", width=1.0)
            text(c, m, b, r"$\hat A$", INK, size="normalsize", gap=0)
            c.arrow((x0 + 1.42, b), (m - 0.45, b), color=INK, width=0.9)
            c.arrow((m + 0.45, b), (x1 - 1.4, b), color=INK, width=0.9)
            text(c, m, y0 + 0.4, r"own functions: $\hat A\psi = a\psi$", INK)
        elif i == 1:
            b = y0 + 1.3
            hard(c, x0 + 0.7, x1 - 0.7, b, b + 1.95, w=0.1)
            cloud(c, swing(0), x0 + 0.7, x1 - 0.7, b, 0.58)
            x = x0 + 0.7 + 2.88 * 0.32
            c.path([(x, b - 0.05), (x - 0.13, b - 0.3), (x + 0.13, b - 0.3)], closed=True, color=INK, fill=INK, width=0.5)
            text(c, m, y0 + 0.4, r"$\langle A\rangle = \int\psi^*\hat A\psi\,\mathrm{d}x$", INK)
        elif i == 2:
            b = y0 + 2.1
            for j, a in ((1, x0 + 0.35), (2, x1 - 1.75)):
                line(c, a, a + 1.4, b)
                wave(c, graph(lambda u: psi(j, u), a, a + 1.4, b, 0.5), b)
                text(c, a + 0.7, b - 1.0, "one half", INK)
            text(c, m, b + 0.1, "+", INK, size="normalsize")
            text(c, m, y0 + 0.4, r"chance of $a_j$: $\lvert c_j\rvert^2$", INK)
        else:
            b = y0 + 1.05
            for k, phase in enumerate((0, math.pi / 2, math.pi)):
                a = x0 + 0.28 + 1.3 * k
                hard(c, a, a + 1.1, b, b + 1.2, w=0.06)
                cloud(c, swing(phase), a, a + 1.1, b, 0.36, width=1.2)
                hand(c, a + 0.55, b + 1.72, 0.3, -30 * k, color=REAL, width=1.1)
                hand(c, a + 0.55, b + 1.72, 0.3 if k else 0.2, -120 * k, color=KINETIC, width=1.1, ring=False)
            text(c, m, y0 + 0.4, r"$\mathrm{i}\hbar\,\partial\Psi/\partial t = \hat H\Psi$", INK)
