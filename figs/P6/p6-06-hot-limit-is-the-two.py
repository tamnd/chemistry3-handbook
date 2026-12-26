"""P6, Chapter 6, fig:oph-hot. The even sum, the odd sum and their mean against T in units of theta_r."""

from _p6_06 import EVEN, FULL, GREY, ODD, STORE, TH, curve, even, graph, odd, page, words

from chb.figlib import figure


@figure("p6-06-hot-limit-is-the-two", size=(FULL, 3.0), kind="graph",
        alt="Sums from 0 to 3 against T over theta from 0 to 5. The even sum starts at 1, the odd sum at 0. They meet at about 2.5. The "
            "mean of one to three lies between them. From 3 on all three run beside the straight line of one half times T over "
            "theta.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.35, 12.9, 6.75), (0, 5.2), (0, 3), [0, 1, 2, 3, 4, 5], [0, 1, 2, 3], r"$T\,/\,\theta_\mathrm{r}$", "sum")
    c.segment(g(0, 0), g(5.2, 2.6), color=GREY, width=1.0, dash="dotted")
    curve(c, g, lambda t: even(t * TH)[0], 0.03, 5.2, EVEN, "even", (0.35, 1.16), width=1.8)
    curve(c, g, lambda t: odd(t * TH)[0], 0.05, 5.2, ODD, "odd", (0.78, 0.12), dash="dashed", width=1.8)
    curve(c, g, lambda t: (even(t * TH)[0] + 3 * odd(t * TH)[0]) / 4, 0.05, 5.2, STORE, width=1.2)
    words(c, *g(1.95, 0.72), r"grey dots: $T/(2\,\theta_\mathrm{r})$", pos="right", color=GREY)
    words(c, *g(1.95, 0.42), "thin line: one quarter even, three quarters odd", pos="right", color=STORE)
    for t, a, b in ((1, "1.0124", "0.4060"), (3, "1.6881", "1.6690"), (5, "2.6737", "2.6735")):
        assert (f"{even(t * TH)[0]:.4f}", f"{odd(t * TH)[0]:.4f}") == (a, b)
