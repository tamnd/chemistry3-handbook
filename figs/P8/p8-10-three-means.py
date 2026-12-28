"""P8, Chapter 10, fig:stl-three-means. One mixture and three votes."""

from _p8_10 import BLUE, MIX, ORANGE, RED, STRUT, Paper, means, page, says, tint, words

from chb.figlib import figure


@figure("p8-10-three-means", size=(5.3, 3.2), kind="graph", aspect="auto",
     alt="Three rows over one size scale with steps of ten. In each row a bar stands at 20 nm and one at 200 nm. By count nearly all is at 20 nm, and the mean is 20.2. By mass both bars are equal, and the mean is 110. By light nearly all is at 200 nm, and the mean is 198.")
def three_means(c):
    page(c, 5.3, 3.2)
    p = Paper(c, (3.0, 12.7), (1.3, 7.05), (10, 400), (0, 1), xlog=True)
    p.bottom([10, 20, 50, 100, 200, 400], "diameter, nm", ["10", "20", "50", "100", "200", "400"], grid=True)
    m = means(MIX)
    for k, (name, power, mean, n) in enumerate((("by count", 0, m[0], "20.2"), ("by mass", 3, m[1], "110"), ("by light", 6, m[2], "198"))):
        y = 5.55 - 1.85 * k
        c.segment((3.0, y), (12.7, y), color="ink", width=0.9)
        words(c, 1.6, y + 0.65, name)
        vote = [a * d ** power for a, d in MIX]
        for (a, d), v in zip(MIX, vote):
            x = p.at(d, 0)[0]
            h = max(0.03, 1.3 * v / sum(vote))
            c.polygon([(x - 0.3, y), (x + 0.3, y), (x + 0.3, y + h), (x - 0.3, y + h)], fill=tint(BLUE if d < 100 else ORANGE, 0.45), color=BLUE if d < 100 else ORANGE, width=0.9)
        x = p.at(mean, 0)[0]
        c.polygon([(x, y + 0.02), (x - 0.13, y - 0.24), (x + 0.13, y - 0.24)], fill=RED, color=RED, width=0.5)
        c.text((x + 0.22, y - 0.2), STRUT + "mean " + n, pos="right", color=RED, gap=0, size="small")
    says(c, 13.2, 7.6, "computed")
