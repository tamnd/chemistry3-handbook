"""O2, Chapter 3, fig:imi-two-needs. The rate of the attack and of the loss of water against the pH, on a scale of powers of ten."""
# the model of eq:imi-rate: attack f, loss of water f h/a, with the number 6 and a = 10^-3. The unit is the attack of an amine that is all free

from _o2_03 import FULL, IN, OUT, axes, figure, free, lines, np, page, words

H = 2.75


@figure("o2-03-two-needs", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph with the pH from 0 to 10 across and the rate up, in powers of ten from ten to the minus eight to one. The line of the attack "
            "rises from the left and is flat after pH 6. The line of the loss of water is flat on the left and falls after pH 6. They cross at pH 3. "
            "The lower one of the two is dark at each pH, and its top is near pH 4.5.")
def two_needs(c):
    page(c, FULL, H)
    at = axes(c, (1.5, 1.25, 9.9, 6.3), (0, 10), (-8, 0.6), range(0, 11, 2), [(k, f"$10^{{{k}}}$" if k else "$1$") for k in (0, -2, -4, -6, -8)],
              "pH", "rate, in parts of the fastest attack")
    x = np.linspace(0, 10, 201)
    attack = np.log10([free(p, 6) for p in x])
    leave = attack + 3 - x
    for y, colour in ((attack, IN), (leave, OUT)):
        c.path([at(a, b) for a, b in zip(x, y, strict=True)], color=colour, width=1.1, dash="dashed")
    c.path([at(a, min(b, d)) for a, b, d in zip(x, attack, leave, strict=True)], color="ink", width=2.2)
    p = at(3, np.log10(free(3, 6)))
    c.circle(p, 0.09, color="ink", width=1.2, fill="white")
    c.arrow((p[0], at(0, -5.7)[1]), (p[0], p[1] - 0.18), color="muted", width=0.7)
    lines(c, p[0] + 0.1, at(0, -6.25)[1], ("the slow step", "changes"), "muted")
    q = at(10, 0)
    lines(c, q[0] + 0.2, q[1] - 0.05, ("attack:", "needs free amine"), IN, "right")
    q = at(10, leave[-1])
    lines(c, q[0] + 0.2, q[1] + 0.1, ("water leaves:", "needs acid"), OUT, "right")
    words(c, 10.1, at(0, -3.6)[1], "dark: the slow step", "ink", "right")
