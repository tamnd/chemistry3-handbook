"""I2, Chapter 6, fig:spn-no-choice. Three and eight d electrons give the same picture in both orders of filling."""

from _i2_06 import fill, page, panel, say, seats, unpaired
from chb.figlib import FULL, figure


@figure("i2-06-no-choice-for-three-and-eight", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="For three d electrons and for eight, two fillings stand side by side: one with every orbital single first, the other with the lower shelf full first. Between them is an equals sign. Three electrons sit single below. "
            "Eight are three pairs below and two single ones above.")
def no_choice_for_three_and_eight(c):
    page(c, FULL, 1.75)
    for k, n in enumerate((3, 8)):
        x0 = 0.1 + 6.7 * k
        panel(c, x0, 0.1, x0 + 6.55, 4.35)
        say(c, x0 + 3.27, 3.95, rf"$\mathrm{{d^{n}}}$: {unpaired(n)} single electrons either way")
        assert fill(n, "high") == fill(n, "low")
        for j, spin in enumerate(("high", "low")):
            x = x0 + 1.65 + 3.25 * j
            seats(c, x, 0.95, fill(n, spin), w=0.6, gap=1.25)
            say(c, x, 0.5, "spread out first" if j == 0 else "low places first", small=True, hue="muted")
        say(c, x0 + 3.27, 1.9, "$=$")
