"""O3, Chapter 12: chain length and rate."""

from _o3_12_draw import FULL, page, ACID, axes, computed, GREY, lines, np, words, figure


@figure("o3-12-chain-length-and-rate", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The effective concentration at the end of a soft chain, as a part of its value at 20 links, against the number "
            "of links from 20 to 120. The curve falls from 1 to 0.36 at 40 links, 0.13 at 80 and 0.07 at 120.")
def chain_length_and_rate(c):
    page(c, FULL, 2.7)
    at = axes(c, (1.5, 9.3, 1.1, 6.0), (0, 125), (0, 1.05), [0, 20, 40, 60, 80, 100, 120], [0, 0.25, 0.5, 0.75, 1], "links in the chain", "part of the value at 20 links")
    x = np.linspace(20, 120, 201)
    c.path([at(u, (u / 20) ** -1.46) for u in x], color=ACID, width=2.0, layer=3)
    for n in (20, 40, 80):
        v = (n / 20) ** -1.46
        c.path([at(n, 0), at(n, v), at(0, v)], color=GREY, width=0.7, dash="dashed", layer=1)
        computed(c, *at(n, v), ACID, 0.1)
        words(c, at(n, v)[0] + 0.25, at(n, v)[1] + 0.2, {20: "1", 40: "0.36", 80: "0.13"}[n], ACID, pos="right")
    lines(c, 9.7, 4.6, ["Twice the length", "leaves 36 percent."], pos="right")
    lines(c, 9.7, 3.2, ["the line of the measured", "power, −1.46;", "chains without charge"], "mutedtext", pos="right")
