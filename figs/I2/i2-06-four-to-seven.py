"""I2, Chapter 6, fig:spn-four-to-seven. Four to seven d electrons, spread out and together below."""

from _i2_06 import METAL, bill, fill, page, say, seats, unpaired
from chb.figlib import FULL, figure


@figure("i2-06-four-to-seven", size=(FULL, 3.15), aspect="auto", kind="drawing",
        alt="Four columns for four, five, six and seven d electrons. Upper row, high spin: 4, 5, 4 and 3 single electrons. Lower row, low spin: 2, 1, 0 and 1. Below stands what the change from high to low does: 1 step saved for 1 pair, "
            "2 for 2, 2 for 2, 1 for 1.")
def four_to_seven(c):
    page(c, FULL, 3.15)
    for k, n in enumerate((4, 5, 6, 7)):
        x = 3.15 + 2.95 * k
        say(c, x, 7.6, rf"$\mathrm{{d^{n}}}$")
        for y, spin, rise in ((5.1, "high", 0.75), (2.05, "low", 1.35)):
            seats(c, x, y, fill(n, spin), w=0.56, gap=rise)
            say(c, x + 1.18, y + rise + 0.28, str(unpaired(n, spin)), bold=True, hue=METAL)
        up, pairs = (abs(a - b) for a, b in zip(bill(n, "high", 1, 1)[:2], bill(n, "low", 1, 1)[:2], strict=True))
        assert up == pairs
        say(c, x, 1.25, f"{up} step{'s' * (up > 1)} saved", small=True)
        say(c, x, 0.75, f"{pairs} pair{'s' * (pairs > 1)} made", small=True)
    for y, words, more in ((5.75, "high spin", "small gap"), (2.95, "low spin", "wide gap")):
        say(c, 0.2, y, words, pos="right", bold=True)
        say(c, 0.2, y - 0.45, more, pos="right", hue="muted")
    c.segment((0.2, 4.55), (13.25, 4.55), color="light", width=0.8)
    say(c, 0.2, 0.2, "The bold number beside each filling counts the single electrons.", pos="right", small=True, hue="muted")
