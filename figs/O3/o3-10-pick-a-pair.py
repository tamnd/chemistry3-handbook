"""O3, Chapter 10, fig:may-pick. All pairs of the fixed list as a table of half-lives. Still picture of interactive/pick-a-pair."""

from _o3_10 import CATIONS, GREY, IN, NAMES, OUT, PURPLE, UNDER, YEAR, clock, lgk, page, time, tint, words

from chb.figlib import FULL, figure

H = 3.4
ORDER = ("(Z)-but-2-ene", "styrene", "methylenecyclopentane", "water", "80 % ethanol", "chloride", "propan-1-amine")
LIMIT = 9.0
X0, STEP, W = 4.45, 1.49, 1.46


@figure("o3-10-pick-a-pair", size=(FULL, H), kind="graph",
        alt="A table with six cations as columns, E from 5.47 to -5.53, and seven partners as rows. Each cell has the half-life of the cation, from the limit of diffusion at the "
            "upper right to eleven years for (Z)-but-2-ene with the calmest cation.")
def table(c):
    page(c, FULL, H)
    words(c, 4.1, 8.0, r"$E$ of the cation", pos="left")
    for k, e in enumerate(CATIONS):
        words(c, X0 + STEP * k + W / 2, 8.0, f"${e:.2f}$")
    for r, name in enumerate(ORDER):
        y = 7.15 - 0.82 * r
        words(c, 4.1, y, NAMES.get(name, name), pos="left")
        for k, e in enumerate(CATIONS):
            lg, x = lgk(name, e), X0 + STEP * k
            free = name in ("water", "80 % ethanol")
            t = time(lg)
            ink = PURPLE if t > YEAR else OUT if t > 1 else IN
            c.rounded_rect(x, y - 0.36, x + W, y + 0.36, 0.06, color=None, fill=tint(ink, 0.83 if t > 1 else 0.9), layer=UNDER)
            words(c, x + W / 2, y, "limit" if lg > LIMIT and not free else clock(t))
    y = 1.1
    for x, ink, t in ((1.0, IN, "under a second"), (4.6, OUT, "a second to a year"), (8.9, PURPLE, "more than a year")):
        c.rounded_rect(x, y - 0.17, x + 0.5, y + 0.17, 0.05, color=ink, width=0.7, fill=tint(ink, 0.83))
        words(c, x + 0.65, y, t, pos="right")
    words(c, 6.73, 0.4, "limit: near the speed limit of a liquid, so the equation does not hold (Section 10.5)", GREY)
