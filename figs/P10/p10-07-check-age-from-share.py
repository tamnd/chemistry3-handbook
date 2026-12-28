"""P10, Chapter 7, section 2. The net rates of a standard and four samples, for a check."""

from _p10_07 import CARBON, GREY, page, plot, rect, says, words

from chb.figlib import FULL, figure, tint

H = 2.6
RATES = (("standard", 60.0), ("A", 51.0), ("B", 45.0), ("C", 27.0), ("D", 7.2))


@figure("p10-07-check-age-from-share", size=(FULL, H), kind="graph",
        alt="Five bars of net rates in counts per minute: the standard 60.0, sample A 51.0, sample B 45.0, sample C 27.0 and sample D 7.2.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.0, 12.6, 5.6), (0, 5), (0, 66), (), (0, 20, 40, 60), "", "net rate, counts per minute", grid=True)
    for k, (n, r) in enumerate(RATES):
        (x0, y0), (x1, y1) = at(k + 0.2, 0), at(k + 0.8, r)
        rect(c, x0, y0, x1, y1, colour=GREY if k == 0 else CARBON, fill=tint(GREY if k == 0 else CARBON, 0.65))
        words(c, (x0 + x1) / 2, y1 + 0.25, f"{r:.1f}")
        words(c, (x0 + x1) / 2, 0.65, n)
    says(c, 13.35, 0.2, "invented")
