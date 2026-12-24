"""P6, Chapter 1, fig:thr-same-as-in-p3. Two roads to the entropy of one mole that gets twice the room."""

from _p6_01 import ENERGY, FACTOR, FULL, GREY, MANY, log, page, tint, words

from chb.figlib import figure


@figure("p6-01-same-as-in-p3", size=(FULL, 2.9), kind="map",
        alt="Two columns with steps from top to bottom. Left, heat and temperature: let the gas push a piston "
            "slowly, add up the heat, 1718 joule at 298.15 kelvin, divide by the temperature. Right, count: each "
            "atom has 2 times the places, all atoms together have 2 to the N, take k times the logarithm. Both end "
            "at 5.76 joule per mole and kelvin.")
def f(c):
    page(c, FULL, 2.9)
    R, T = 8.314462618, 298.15
    q = R * T * log(2)
    assert round(q) == 1718 and round(q / T, 2) == 5.76
    left = ("The gas pushes a piston slowly.", r"It takes up the heat 1718 J.", "Divide by 298.15 K.")
    right = ("Each atom has 2 times the places.", r"$N$ atoms: ways $\times\,2^N$", r"Take $k$ times the logarithm.")
    for x0, title, steps, col in ((0.2, "Heat and temperature (P3)", left, ENERGY), (7.0, "Counting (this chapter)", right, MANY)):
        words(c, x0 + 3.05, 6.95, title, color=col)
        for i, s in enumerate(steps):
            y = 5.55 - 1.35 * i
            c.rounded_rect(x0, y, x0 + 6.1, y + 0.8, 0.12, color=col, width=0.9, fill=tint(col, 0.93))
            words(c, x0 + 3.05, y + 0.4, s)
            c.arrow((x0 + 3.05, y - 0.03), (x0 + 3.05 if i < 2 else 6.65 + (0.9 if x0 > 5 else -0.9), y - 0.52), color=col)
    c.rounded_rect(3.6, 1.25, 9.7, 2.27, 0.12, color=FACTOR, width=1.3, fill=tint(FACTOR, 0.88))
    c.label((6.65, 1.76), r"\Delta S = 5.76\ \mathrm{J/(K\,mol)}", pos="center", color=FACTOR)
    words(c, 6.65, 0.6, "for one mole of an ideal gas and twice the room", color=GREY)
