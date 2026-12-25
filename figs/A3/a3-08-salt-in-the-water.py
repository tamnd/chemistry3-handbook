"""A3, Chapter 8, fig:ppr-salt. Three strips with a front and empty places for the guess."""

from _a3_08 import GREY, math, np, page, strip, words

from chb.figlib import FULL, figure

H = 3.0


@figure("a3-08-salt-in-the-water", size=(FULL, H), kind="drawing",
        alt="Three strips, named plain, salt and sugar, each with a start line and a front. On each strip are two dashed empty rings with question marks. Beside "
            "them a line reads: my guess and my reason.")
def salt(c):
    page(c, FULL, H)
    for k, t in enumerate(("plain", "salt", "sugar")):
        x = 1.7 + 2.6 * k
        at = strip(c, x, 1.75, 1.5, 0.075, front=60, low=-9, high=68)
        for mm in (22, 42):
            pts = [(x + 0.38 * math.cos(a), at(mm) + 0.33 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)]
            c.path(pts, color=GREY, width=1.1, dash="dashed")
            words(c, x, at(mm), "?", "mutedtext")
        words(c, x, 0.55, t)
    for y, t in ((6.3, "My guess for salt:"), (4.5, "My guess for sugar:"), (2.7, "My reason:")):
        words(c, 9.0, y, t, pos="right")
        c.segment((9.0, y - 0.85), (13.2, y - 0.85), color=GREY, width=0.8)
