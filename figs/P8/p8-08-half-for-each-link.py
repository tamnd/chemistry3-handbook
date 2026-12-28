"""P8, Chapter 8: the cmc of five sulfates against the length of the tail, on a scale of factors of ten."""

from _p8_08 import EDGE, FULL, HEAD, A, B, CHAINS, curve, dot, figure, page, plot, says, words

assert list(CHAINS) == [8, 10, 12, 14, 16] and round(CHAINS[8] / CHAINS[16], -1) == 260


@figure("p8-08-half-for-each-link", size=(FULL, 3.3), kind="graph",
        alt="The cmc in millimoles per litre against the number of carbons in the tail, from 8 to 16. The scale on the left goes in factors "
            "of ten. Five measured points, 136, 33, 8.6, 2.2 and 0.52, stand on one straight line. Two carbons more make the cmc four "
            "times smaller.")
def half(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.5, 1.45, 12.8, 7.1), (7, 17), (0.3, 300), (8, 10, 12, 14, 16), (1, 10, 100), "carbons in the tail", "cmc, mmol/L",
              grid=True, logy=True)
    curve(c, at, lambda n: 1000 * 10 ** (A + B * n), 7.3, 16.7, EDGE, 1.5)
    for n, v in CHAINS.items():
        dot(c, at(n, v), r=3.4)
        words(c, at(n, v)[0] + 0.15, at(n, v)[1] + 0.3, f"{v:.2g}" if v < 100 else "136", pos="right")
    p, q = at(12, CHAINS[12]), at(14, CHAINS[14])
    c.path([p, (p[0], q[1]), q], color=HEAD, width=1.2, dash="dashed")
    words(c, p[0] - 0.12, (p[1] + q[1]) / 2, ["four times", "less"], pos="left", colour=HEAD)
    words(c, q[0] - 0.35, q[1] - 0.32, "two carbons more", pos="left", colour=HEAD)
    says(c, 12.9, 0.3, "measured, sulfates at 40 °C")
