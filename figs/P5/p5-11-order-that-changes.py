"""P5, Chapter 11, fig:pes-order. The first prices of nitrogen and oxygen on one scale."""

from _p5 import LOST, SHAKE, STRUT, page, says

from chb.figlib import FULL, figure

N2 = ((15.58, r"$\sigma$"), (16.70, r"$\pi$"), (18.75, r"$\sigma^*$"))
O2 = ((12.07, r"$\pi^*$"), (16.10, r"$\pi$"), (18.17, r"$\sigma$"))


@figure("p5-11-order-that-changes", size=(FULL, 3.2), kind="energy-profile",
        alt="Two columns of prices on one scale from 12 to 19 electronvolts. Nitrogen: sigma 15.58, pi 16.70, sigma star 18.75. Oxygen: pi star 12.07, pi 16.10, "
            "sigma 18.17. A solid line joins sigma with sigma and a dashed line joins pi with pi, and the two lines cross.")
def order(c):
    page(c, FULL, 3.2)

    def y(e):
        return 0.55 + 0.92 * (e - 12)

    c.arrow((1.6, 0.3), (1.6, 7.45), width=1.0)
    for e in range(12, 20):
        c.segment((1.5, y(e)), (1.6, y(e)), width=0.8)
        c.text((1.5, y(e)), f"{e}", pos="left", size="small", gap=2)
    c.text((0.4, 7.85), STRUT + "price in eV", pos="right", color="mutedtext")
    for x, items, name in ((3.4, N2, r"nitrogen, $\mathrm{N_2}$"), (8.8, O2, r"oxygen, $\mathrm{O_2}$")):
        c.text((x + 0.75, 7.75), STRUT + name)
        for e, sym in items:
            c.segment((x, y(e)), (x + 1.5, y(e)), width=1.8)
            left = x < 5
            c.text((x - 0.1 if left else x + 1.6, y(e)), f"{e:.2f}", pos="left" if left else "right")
            c.text((x + 0.75, y(e) + 0.27), sym)
    c.segment((4.95, y(15.58)), (8.75, y(18.17)), color=LOST, width=1.5)
    c.segment((4.95, y(16.70)), (8.75, y(16.10)), color=SHAKE, width=1.5, dash="dashed")
    c.text((7.35, y(17.6)), r"$\sigma$ to $\sigma$", pos="above left", color=LOST)
    c.text((7.7, y(16.2)), r"$\pi$ to $\pi$", pos="below", color=SHAKE, gap=4)
    says(c, 13.35, 0.4, "measured")
