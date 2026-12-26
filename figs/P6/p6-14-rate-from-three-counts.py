"""P6, Chapter 14, fig:top-three-counts. The rate constant as a product of traffic, share and price."""

from _p6_14 import exp, FACTOR, FULL, GREY, MANY, often, page, rect, ROOM, SMALL, WAY, words

from chb.figlib import figure


@figure("p6-14-rate-from-three-counts", size=(FULL, 2.3), kind="drawing",
        alt="Three cards with signs of multiplication between them: traffic 6.2 times ten to the 12 in a second, share 2 of 20 "
        "states, price e to the minus 10. The result is 2.8 times ten to the 7 in a second.")
def f(c):
    page(c, FULL, 2.3)
    rate = often(ROOM) * 2 / 20 * exp(-10)
    assert f"{rate:.1e}" == "2.8e+07"
    for i, (name, big, small, note, color) in enumerate((
            ("traffic", "$\\frac{kT}{h}$", "$6.2\\times10^{12}$ in 1 s", "one number for all", WAY),
            ("share", "$\\frac{q^\\ddagger}{q_\\mathrm{A}}$", "$2/20 = 0.1$", "the shape", MANY),
            ("price", "$\\mathrm{e}^{-\\Delta E_0^\\ddagger/(RT)}$", "$\\mathrm{e}^{-10} = 4.5\\times10^{-5}$", "the hill", FACTOR))):
        x = 0.3 + 3.45 * i
        rect(c, x, 1.0, x + 2.95, 4.9, color=color, fill=color, k=0.9, width=1.2)
        words(c, x + 1.475, 4.45, name, color=color)
        words(c, x + 1.475, 3.35, big)
        words(c, x + 1.475, 2.25, small, size=SMALL)
        words(c, x + 1.475, 1.45, note, size=SMALL, color=GREY)
        words(c, x + 3.2, 2.95, "$\\times$" if i < 2 else "$=$")
    words(c, 11.95, 3.25, "$2.8\\times10^7$")
    words(c, 11.95, 2.6, "in 1 s")
