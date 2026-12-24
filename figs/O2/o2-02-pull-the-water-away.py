"""O2, Chapter 2, fig:add-pull-water. One hundred starting molecules of ethanal: the share that is acetal when all the water stays, and when nine of ten
water molecules are caught. The shares follow from K = 1.1 and one molecule of ethanal with two of ethanol."""

from _o2_02 import FULL, K, NEW, card, dots, figure, full, molecules, page, say, share

H = 2.9
K = 1.1


def share(kept, b=2.0):
    """The share that has become acetal, by halving: x * kept x * (all molecules) = K (1 - x)(b - 2x)^2."""
    low, high = 0.0, min(1.0, b / 2)
    for _ in range(80):
        x = (low + high) / 2
        if x * kept * x * (1 + b - x - (1 - kept) * x) > K * (1 - x) * (b - 2 * x) ** 2:
            high = x
        else:
            low = x
    return low


@figure("o2-02-pull-the-water-away", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two boxes with one hundred dots each. Left, all the water stays: 49 full dots are acetal, and 49 blue drops of water are beside them. Right, nine of ten water molecules are "
            "caught: 73 dots are acetal, 7 drops of water are free, and 66 are in a net.")
def pull(c):
    page(c, FULL, H)
    for x0, kept, head in ((0.05, 1.0, "all the water stays"), (6.8, 0.1, "nine of ten water molecules are caught")):
        n = round(100 * share(kept))
        free = round(kept * 100 * share(kept))
        card(c, x0, 1.0, x0 + 6.6, 6.6)
        say(c, x0 + 3.3, 6.98, head)
        dots(c, x0 + 0.45, 3.1, 100, n, 10, step=0.31, r=0.105)
        say(c, x0 + 1.85, 1.95, f"{n} acetal,", f"{100 - n} ethanal", pos="center")
        wx = x0 + 4.15
        for i in range(n):
            p = (wx + 0.31 * (i % 7), 5.89 - 0.31 * (i // 7))
            out = i >= free
            c.circle(p, 0.09, color=NEW if not out else "muted", width=0.7, fill=NEW if not out else "white")
        if kept < 1:
            c.rounded_rect(wx - 0.2, 5.89 - 0.31 * ((n - 1) // 7) - 0.2, wx + 6 * 0.31 + 0.2, 5.89 - 0.155, 0.1, color="muted", width=0.9, dash="dashed")
        words = (f"{free} water",) if kept == 1 else (f"{free} water, free", f"{n - free} caught")
        say(c, wx + 0.93, 1.95, *words, colour=NEW)
    dots(c, 1.0, 0.4, 1, 1, 1, r=0.105)
    say(c, 1.25, 0.4, "an acetal molecule", pos="right")
    dots(c, 5.0, 0.4, 1, 0, 1, r=0.105)
    say(c, 5.25, 0.4, "an ethanal molecule", pos="right")
    c.circle((9.3, 0.4), 0.09, color=NEW, width=0.7, fill=NEW)
    say(c, 9.55, 0.4, "a water molecule", pos="right")
