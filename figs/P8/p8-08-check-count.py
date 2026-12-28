"""P8, Chapter 8: a cup with 16 mmol/L of soap, half of it single and half of it in balls."""

from _p8_08 import FULL, cut, figure, glass, page, singles, surface, words

SINGLE, IN_BALLS, MEMBERS = 8, 8, 60
assert SINGLE / (IN_BALLS / MEMBERS) == 60


@figure("p8-08-check-count", size=(12.6 / 2.54, 2.6), kind="particles",
        alt="A cup of soap water with a full surface, single molecules and two balls. Words beside it: 16 millimoles in one litre, 8 of "
            "them single, 8 of them in balls, sixty members in each ball. How many singles for one ball?")
def count(c):
    page(c, 12.6 / 2.54, 2.6)
    glass(c, 0.6, 0.6, 6.6, 6.2, 4.9)
    surface(c, 0.7, 6.5, 4.9, 19, length=0.7, r=0.13, lean=4)
    cut(c, (2.2, 2.9), 16, length=0.75, r=0.13, core=0.08)
    cut(c, (5.1, 2.1), 16, length=0.75, r=0.13, core=0.08, start=70)
    singles(c, [(1.0, 1.1, 20), (3.7, 4.2, 200), (3.45, 1.3, 80), (5.0, 4.05, 10), (6.2, 3.9, 200), (1.0, 4.2, 10)], length=0.6, r=0.12)
    words(c, 7.2, 5.4, "16 mmol of soap in a litre:", pos="right", gap=0)
    words(c, 7.2, 4.7, "8 mmol single", pos="right", gap=0)
    words(c, 7.2, 4.1, "8 mmol in balls", pos="right", gap=0)
    words(c, 7.2, 3.4, "60 members in each ball", pos="right", gap=0)
    words(c, 7.2, 2.3, ["How many singles", "for one ball?"], pos="right", gap=0)
    assert FULL
