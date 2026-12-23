"""P4, Chapter 4, fig:ste-k-is-a-ratio. Two constants of a step and the number that ties them."""

from _p4_04 import BACK, BWD, FORWARD, FULL, FWD, K99, T99, card, ce, page, stream, tint

from chb.figlib import figure

I = list(T99).index(700)                               # noqa: E741
assert (FWD[I], BWD[I]) == (0.172, 0.00310) and round(K99[I], 1) == 52.9 and round(FWD[I] / BWD[I], 1) == 55.5


@figure("p4-04-k-is-a-ratio", size=(FULL, 1.75), kind="mechanism",
        alt="Left the step H2 and I2 give 2 HI with a forward arrow, k1 is 0.172, and a backward arrow, k-1 is 0.00310. Right three cards: the ratio of the two is 55.5, and the constant K from the "
            "amounts at rest is 52.9. Measured in three separate ways.")
def ratio(c):
    page(c, FULL, 1.75)
    c.label((1.2, 2.35), ce("H2 + I2"), pos="center")
    c.label((6.2, 2.35), ce("2HI"), pos="center")
    stream(c, (2.35, 2.62), (5.45, 2.62), 0.2, FORWARD)
    stream(c, (5.45, 2.08), (2.35, 2.08), 0.2, BACK)
    c.label((3.9, 3.35), r"k_1 = 0.172", pos="center", color=FORWARD)
    c.label((3.9, 1.35), r"k_{-1} = 0.00310", pos="center", color=BACK)
    card(c, 7.5, 2.4, 13.3, 4.1, FORWARD, tint(FORWARD, 0.94))
    c.text((7.75, 3.75), "from two rates:", pos="right", gap=0, color="muted")
    c.label((10.4, 2.98), r"\frac{k_1}{k_{-1}} = \frac{0.172}{0.00310} = 55.5", pos="center")
    card(c, 7.5, 0.35, 13.3, 2.05, "muted")
    c.text((7.75, 1.7), "from the amounts at rest:", pos="right", gap=0, color="muted")
    c.label((10.4, 0.93), r"K = \frac{[\mathrm{HI}]^2}{[\mathrm{H_2}][\mathrm{I_2}]} = 52.9", pos="center")
