"""F6, Chapter 6, fig:atw-check-equivalent. Four cards with a number on each."""

from _f6_06 import B1814, INK, SOURCE, card, figure, page, say


CARDS = (("A", ["40 parts of copper take", "up 10 parts of oxygen."]), ("B", ["Copper has 64.5, if black", "oxide is CuO and oxygen", "has 16."]),
         ("C", ["100 parts of black oxide", "hold 80.1 parts of copper."]), ("D", ["Two volumes of hydrogen", "go with one of oxygen."]))
assert round(0.08 * B1814["copper"], 1) == 64.5 and round(100 * 806.48 / 1006.48, 1) == 80.1


@figure("f6-06-check-equivalent", size=(4.77, 1.75), aspect="auto", kind="drawing",
        alt="Four cards. A: 40 parts of copper take up 10 parts of oxygen. B: copper has 64.5, if black oxide is CuO and oxygen "
            "has 16. C: 100 parts of black oxide hold 80.1 parts of copper. D: two volumes of hydrogen go with one of oxygen.")
def check_equivalent(c):
    page(c, 4.77, 1.75)
    for k, (letter, words) in enumerate(CARDS):
        x0, y0 = 0.1 + 6.03 * (k % 2), 2.3 - 2.2 * (k // 2)
        card(c, x0, y0, x0 + 5.85, y0 + 2.0, SOURCE)
        say(c, x0 + 0.5, y0 + 1.0, rf"\textbf{{{letter}}}", color=SOURCE, size="large")
        say(c, x0 + 1.1, y0 + 1.0 + 0.225 * (len(words) - 1), [w.replace("CuO", r"$\mathrm{CuO}$") for w in words], pos="right", color=INK, lead=0.45)
