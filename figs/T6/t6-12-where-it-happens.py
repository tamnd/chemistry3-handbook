"""T6, Chapter 12, Section 12.3. Three films from the side."""

# names
from _t6 import A, GREY, LINE, mol, page, rect, says, scatter, tint, words
from _t6_12 import REACT, SKIN, liquid, star

from chb.figlib import FULL, figure
# end

H = 3.35


@figure("t6-12-where-it-happens", size=(FULL, H), kind="particles",
        alt="Three films from the side, each with a bubble on the left and the bulk on the right. Violet balls are the gas, green stars are molecules that have reacted. Slow: balls all through the film and stars only in the bulk. Middle: stars in the film and in the bulk. Fast: stars only close to the skin, and nothing beyond.")
def way(c):
    page(c, FULL, H)
    names = (("slow", "Ha = 0.1", 14, (), 9), ("middle", "Ha = 1", 9, ((0.25, 0.5), (0.5, 0.25), (0.62, 0.72), (0.85, 0.42)), 5), ("fast", "Ha = 10", 0, ((0.06, 0.12), (0.12, 0.3), (0.05, 0.45), (0.17, 0.55), (0.08, 0.66), (0.22, 0.2), (0.1, 0.86), (0.05, 0.78), (0.2, 0.9), (0.28, 0.42)), 0))
    for i, (name, ha, balls, stars, far) in enumerate(names):
        y0 = 5.55 - 2.2 * i
        y1 = y0 + 1.75
        words(c, 0.1, (y0 + y1) / 2 + 0.22, name, pos="right")
        words(c, 0.1, (y0 + y1) / 2 - 0.22, ha, pos="right", colour="mutedtext")
        for x, y in scatter(20, 2.0, y0, 4.5, y1, 0.11, seed=5 + i):
            mol(c, x, y, "A", 0.09)
        rect(c, 4.5, y0, 9.0, y1, colour=None, width=0, fill=tint(A, 0.9))
        liquid(c, 9.0, y0, 13.3, y1)
        c.segment((4.5, y0), (4.5, y1), color=SKIN, width=2.0)
        c.segment((9.0, y0), (9.0, y1), color=GREY, width=1.0, dash="dashed")
        # the gas gets thinner on its way through the film
        got = scatter(16, 4.65, y0, 9.0, y1, 0.17, seed=11 + 3 * i)
        keep = sorted(got, key=lambda p: p[0])
        if name == "slow":
            keep = [p for j, p in enumerate(keep) if j < 8 or j % 2 == 0]
        elif name == "middle":
            keep = [p for p in keep if all(abs(p[0] - 4.5 - 4.5 * u) + abs(p[1] - y0 - 1.75 * v) > 0.45 for u, v in stars)]
            keep = [p for j, p in enumerate(keep) if j < 5 or j % 3 == 0]
        else:
            keep = [(4.66, y0 + 0.5), (5.0, y0 + 0.78), (5.2, y0 + 1.22)]
        for x, y in keep:
            mol(c, x, y, "A", 0.09)
        for u, v in stars:
            star(c, 4.5 + 4.5 * u + 0.12, y0 + 1.75 * v)
        if name == "slow":
            for x, y in ((9.7, y0 + 0.95), (10.6, y0 + 0.25), (11.6, y0 + 0.75), (12.8, y0 + 1.4)):
                mol(c, x, y, "A", 0.09)
        for x, y in scatter(far, 9.1, y0, 13.2, y1, 0.17, seed=23 + i) if far else ():
            star(c, x, y)
    for x, t in ((3.25, "bubble"), (6.75, "film"), (11.15, "bulk")):
        words(c, x, 7.75, t)
    mol(c, 0.25, 0.65, "A", 0.09)
    words(c, 0.4, 0.65, "gas", pos="right")
    star(c, 1.75, 0.65)
    words(c, 1.95, 0.65, "has reacted", pos="right")
    says(c, 13.35, 0.25, "drawn, not to scale")
