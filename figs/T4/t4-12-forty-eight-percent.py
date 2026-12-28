"""T4, Chapter 12, Section 5. The best case for petrol, chain by chain."""

from _t4_12 import FULL, GREY, PETROL, figure, page, plot, rect, says, share, tint, words

H = 2.7
A = (20 / 132) ** (1 / 7)
assert abs(A - 0.764) < 0.001 and round(100 * sum(share(n, A) for n in range(5, 12))) == 48


@figure("t4-12-forty-eight-percent", size=(FULL, H), kind="graph",
        alt="A bar graph of the share of the mass for chains of 1 to 30 carbon atoms at alpha 0.76. The bars rise from 6 percent at one carbon atom to 9.5 percent at three and four, and then fall slowly to nearly nothing at 30. The bars from 5 to 11 are teal and add up to 48 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 12.8, 5.5), (0.3, 30.7), (0, 11), (1, 5, 11, 20, 30), (0, 5, 10), "carbon atoms in the chain", "percent of the mass", True)
    for n in range(1, 31):
        (x0, y0), (x1, y1) = at(n - 0.35, 0), at(n + 0.35, 100 * share(n, A))
        ink = PETROL if 5 <= n <= 11 else GREY
        rect(c, x0, y0, x1, y1, colour=ink, fill=tint(ink, 0.25 if ink == PETROL else 0.7), width=0.8)
    words(c, at(10.4, 0)[0], at(1, 8.6)[1], r"C5 to C11: 48 \%", pos="right", colour=PETROL, halo=True)
    words(c, at(15.4, 0)[0], at(1, 4.0)[1], r"all the rest: 52 \%", pos="right", colour="mutedtext", halo=True)
    says(c, 13.3, 6.45, r"computed for $\alpha = 0.76$")
