"""P6, Chapter 14, fig:top-both-roads. Both roads to the rate of hard balls, line by line."""

from _p6_14 import arrow, by_collisions, by_states, DALTON, FULL, K_B, LIGHT, MANY, page, pair_mass, pi, rect, sqrt, WAY, words

from chb.figlib import figure


@figure("p6-14-collisions-or-count", size=(FULL, 3.0), kind="drawing",
        alt="A table with two columns. By collisions: disc, mean speed, product. By counting: open states of flying, open states of "
        "turning, traffic. Both end in one frame: 3.86 times ten to the minus 10 cubic centimetres in a second.")
def f(c):
    page(c, FULL, 3.0)
    speed = sqrt(8 * K_B * 300 / (pi * pair_mass(1.008, 2.016) * DALTON))
    assert f"{speed:.0f}" == "3074" and f"{by_states(*LIGHT, 300):.3g}" == f"{by_collisions(*LIGHT, 300):.3g}" == "3.86e-10"
    for x, name, color, body in ((0.4, "by collisions", WAY, ("a disc: $\\pi d^2 = 0.1257$ nm$^2$", "mean speed: 3074 m/s", "disc times speed")),
                                 (6.95, "by counting", MANY, ("a surface: $4\\pi d^2 = 0.5027$ nm$^2$", "a thickness: $\\Lambda_\\mu = 0.1230$ nm",
                                                              "times $kT/h = 6.25\\times10^{12}$ in 1 s"))):
        rect(c, x, 2.35, x + 6.15, 7.0, color=color, width=1.2, fill=color, k=0.94)
        words(c, x + 0.25, 6.5, name, pos="right", color=color)
        c.segment((x + 0.25, 6.1), (x + 5.9, 6.1), color=color, width=0.8)
        for i, s in enumerate(body):
            words(c, x + 0.25, 5.45 - 1.05 * i, s, pos="right")
        arrow(c, (x + 3.07, 2.3), (6.7 + (-1.6 if x < 1 else 1.6), 1.45), color=color, width=1.8)
    rect(c, 3.6, 0.45, 9.8, 1.4, width=1.6)
    words(c, 6.7, 0.92, "$k_\\mathrm{r} = 3.86\\times10^{-10}$ cm$^3$/s")
