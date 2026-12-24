"""B1, Chapter 8, fig:mmk-one-enzyme. One enzyme during the same time at three amounts of substrate. Still picture of a model to move."""

from _b1 import PROTEIN, page, tint
from _b1_08 import law, say
from chb.figlib import FULL, figure

TIME = 24                                                 # the length of the strip, in acts
CASES = ((1 / 3, r"$\frac{1}{3}\,K_\mathrm{M}$"), (1, r"$K_\mathrm{M}$"), (5, r"$5\,K_\mathrm{M}$"))


@figure("b1-08-slide-the-substrate", size=(FULL, 2.3), kind="drawing",
        alt="Three strips of the same length for one enzyme. At a third of K M there are 6 dark blocks with long gaps, at K M 12 blocks with gaps as long as the blocks, at five times K M 20 blocks "
            "with narrow gaps. All blocks are equally long.")
def draw(c):
    page(c, FULL, 2.3)
    x, w, h = 1.75, 9.3, 0.85
    say(c, (x + w + 0.2, 5.3), "acts", colour="mutedtext", gap=0)
    say(c, (x + w + 1.1, 5.3), "full", colour="mutedtext", gap=0)
    for k, (s, name) in enumerate(CASES):
        y = 4.0 - 1.25 * k
        turn = 1 + 1 / s                                  # one wait and one act, in acts
        n = round(TIME / turn)
        assert abs(n * turn - TIME) < 1e-9 and abs(n / TIME - law(s)) < 1e-9
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="#FFFFFF", color=None)
        for i in range(n):
            a = x + w * (i * turn + 1 / s) / TIME
            c.polygon([(a, y), (a + w / TIME, y), (a + w / TIME, y + h), (a, y + h)], fill=tint(PROTEIN, 0.1), color="white", width=0.5)
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=None, color="muted", width=0.8)
        say(c, (x - 0.1, y + h / 2), name, "left", gap=3)
        say(c, (x + w + 0.2, y + h / 2), f"{n}", gap=0)
        say(c, (x + w + 1.1, y + h / 2), rf"{100 * n / TIME:.0f}\%", gap=0)
    c.arrow((x, 1.1), (x + w, 1.1), width=1.0)
    say(c, (x + w / 2, 1.05), "time", "below", colour="mutedtext", gap=3)
    a = w / TIME
    c.polygon([(x, 0.2), (x + a, 0.2), (x + a, 0.5), (x, 0.5)], fill=tint(PROTEIN, 0.1), color=None)
    say(c, (x + a, 0.35), r"one act, $1/k_\mathrm{cat}$")
