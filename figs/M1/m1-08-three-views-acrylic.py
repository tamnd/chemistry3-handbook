"""M1, Chapter 8, fig:cei-three-views. Acrylic glass as a block, as a chain and as the unit between brackets."""

from _m1_08 import FULL, GREY, W, chain, figure, lines, page, panel, repeat, tint, walk, words


@figure("m1-08-three-views-acrylic", size=(FULL, 2.15), kind="three-views",
        alt="Three panels. Left: a clear block in front of a striped wall. Middle: three bent chains of balls. Right: the repeat unit of acrylic glass between brackets, with a methyl group and an ester group on one carbon atom.")
def f(c):
    page(c, FULL, 2.15)
    cut = (0.1, 4.0, 8.6, W - 0.1)
    for k, t in enumerate(("what you see", "what you imagine", "what you write")):
        panel(c, cut[k] + (0.08 if k else 0), 0.1, cut[k + 1] - 0.08, 4.75, k=0.95)
        words(c, (cut[k] + cut[k + 1]) / 2, 5.05, r"\textbf{" + t + "}")
    for k in range(7):
        c.segment((0.45 + 0.5 * k, 1.0), (0.45 + 0.5 * k, 4.4), color="#D6C6A8", width=2.2)
    x0, y0, x1, y1, d = 0.75, 1.25, 2.85, 3.0, 0.5
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("#0EA5E9", 0.78), color="#0369A1", width=1.0)
    c.polygon([(x0, y1), (x1, y1), (x1 + d, y1 + d), (x0 + d, y1 + d)], fill=tint("#0EA5E9", 0.88), color="#0369A1", width=1.0)
    c.polygon([(x1, y0), (x1 + d, y0 + d), (x1 + d, y1 + d), (x1, y1)], fill=tint("#0EA5E9", 0.66), color="#0369A1", width=1.0)
    for k in range(5):
        c.segment((0.95 + 0.42 * k + 0.09, y0 + 0.05), (0.95 + 0.42 * k + 0.09, y1 - 0.05), color="#A9C3C9", width=1.8)
    words(c, 2.05, 0.55, "a clear block", GREY)
    for y, s in ((3.85, 4), (2.75, 11), (1.65, 5)):
        chain(c, walk(13, (4.45, y), 0.29, 30, seed=s, toward=0), r=0.1)
    lines(c, 6.3, 0.62, ["one ball is one unit"], GREY)
    repeat(c, "methyl-methacrylate", 10.75, 2.0, swap=True, tail=0.75)
