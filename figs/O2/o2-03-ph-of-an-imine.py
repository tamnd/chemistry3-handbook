"""O2, Chapter 3, fig:imi-slide. The model for one pH and one amine. The still twin of interactive/ph-of-an-imine."""
# at the start: pH 4.5 and the number 6. The slow step changes at pH 3. A bar is the part of the whole time that one step takes: h/(a + h) for
# the attack and a/(a + h) for the loss of water

from _o2_03 import FULL, IN, OUT, axes, figure, free, np, page, rate, top, words

H = 2.6
PH, NUMBER = 4.5, 6.0


@figure("o2-03-ph-of-an-imine", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, a graph of the rate against the pH from 0 to 12: a bell with a dot at its top, at pH 4.5. Right, two bars. The bar of the attack is "
            "short, 3 percent of the time, and the bar of the loss of water is long, 97 percent of the time.")
def slide(c):
    page(c, FULL, H)
    at = axes(c, (1.0, 1.25, 7.3, 5.4), (0, 12), (0, 1.1), range(0, 13, 2), [(0, "$0$"), (1, "$1$")], "pH", "rate, in parts of the top")
    x = np.linspace(0, 12, 241)
    t = rate(top(NUMBER), NUMBER)
    c.path([at(p, rate(p, NUMBER) / t) for p in x], color="ink", width=1.7)
    p = at(PH, rate(PH, NUMBER) / t)
    c.segment((p[0], at(0, 0)[1]), p, color="accent", width=0.9, dash="dashed")
    c.circle(p, 0.11, color="accent", fill="accent")
    words(c, 8.0, 5.7, f"pH {PH}, number {NUMBER:.0f}", "ink", "right")
    words(c, 8.0, 5.15, f"free amine: {100 * free(PH, NUMBER):.1f} \\%", "ink", "right")
    h, a = 10.0 ** -PH, 1e-3
    words(c, 8.0, 4.3, "part of the time", "muted", "right")
    for y, share, colour, name in ((3.2, h / (a + h), IN, "attack of the amine"), (1.75, a / (a + h), OUT, "water leaves")):
        words(c, 8.0, y + 0.45, name, colour, "right")
        c.polygon([(8.0, y - 0.2), (12.2, y - 0.2), (12.2, y + 0.15), (8.0, y + 0.15)], color="muted", width=0.6)
        c.polygon([(8.0, y - 0.2), (8.0 + 4.2 * share, y - 0.2), (8.0 + 4.2 * share, y + 0.15), (8.0, y + 0.15)], fill=colour, color=None)
        words(c, 12.35, y, f"{100 * share:.0f} \\%", colour, "right")
