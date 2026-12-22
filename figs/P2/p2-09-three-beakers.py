"""P2, Chapter 9, fig:buf-three-beakers. Three buffers with one ratio and one pH, but with other amounts and volumes."""

from _p2_09 import ethanoate, partner, places

from chb.figlib import FULL, figure, tint

CASES = ((10, 100), (10, 200), (3, 100))               # mmol of each partner, mL
assert [round(ethanoate(n, n, 0, v), 2) for n, v in CASES] == [4.76, 4.76, 4.76]
W, H = 4.6, 2.75                                       # the width of a beaker, and the height of 100 mL in it


@figure("p2-09-three-beakers", size=(FULL, 2.1), kind="particles",
        alt="Three beakers. The first has 10 particles of the acid and 10 of its base in 100 mL, the second the same in 200 mL, and the third 3 "
            "of each in 100 mL. Under each stands pH 4.76.")
def three_beakers(c):
    for k, (n, v) in enumerate(CASES):
        x0, level = 6.9 * k, H * v / 100
        c.path([(x0, 0), (x0 + W, 0), (x0 + W, level), (x0, level)], closed=True, color=None, fill=tint("accent", 0.88))
        c.path([(x0, 6.2), (x0, 0), (x0 + W, 0), (x0 + W, 6.2)], width=1.0)
        c.segment((x0, level), (x0 + W, level), color="muted", width=0.8)
        for m, at in enumerate(places(2 * n, (x0 + 0.4, 0.4, x0 + W - 0.55, level - 0.4), 0.72, seed=5 + k)):
            partner(c, at, "HA" if m % 2 else "A-", r=0.25)
        c.text((x0 + W / 2, -0.55), f"{n} and {n} mmol, {v} mL", pos="center")
        c.label((x0 + W / 2, -1.35), "\\mathrm{pH}\\ 4.76", pos="center")
    c.view(-0.1, 18.5, -1.7, 6.3)
