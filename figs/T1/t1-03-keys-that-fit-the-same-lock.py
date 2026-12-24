"""T1, Chapter 3, Section 4. Three balances for two substances. The third one is the sum of the first two."""

from _t1 import SUGAR, WATER, page, words
from _t1_03 import key
from _t1_numbers import JUICE, STEAM_OFF, SYRUP

from chb.figlib import FULL, figure

H = 2.15
ROWS = [("sugar", JUICE["sugar"], SYRUP["sugar"], 0.0), ("water", JUICE["water"], SYRUP["water"], STEAM_OFF["water"])]
WHOLE = [a + b for a, b in zip(ROWS[0][1:], ROWS[1][1:])]
assert [f"{v:.1f}" for v in WHOLE] == ["1000.0", "230.8", "769.2"] and abs(WHOLE[0] - WHOLE[1] - WHOLE[2]) < 1e-9


@figure("t1-03-keys-that-fit-the-same-lock", size=(FULL, H), kind="drawing",
        alt="An addition of two lines. Sugar: 150.0 is 150.0 plus 0. Water: 850.0 is 80.8 plus 769.2. A line is drawn under them. The sum of the two is the whole mass: 1000.0 is 230.8 plus 769.2. Beside the first two lines stand two keys with the words new, and beside the third a grey key with the words a copy.")
def way(c):
    page(c, FULL, H)
    cols = (4.3, 6.6, 8.9)
    for x, t in zip(cols, ("juice", "syrup", "steam")):
        words(c, x, 4.95, t, pos="left", colour="mutedtext")
    for k, (name, *v) in enumerate([*ROWS, ("whole mass", *WHOLE)]):
        y = (4.1, 3.2, 1.75)[k]
        colour = (SUGAR, WATER, "ink")[k]
        words(c, 0.3, y, name, pos="right", colour=colour)
        for x, q in zip(cols, v):
            words(c, x, y, f"{q:.1f}" if q else "0", pos="left")
        words(c, 4.85, y, "=")
        words(c, 7.15, y, "+")
        key(c, 10.0, y, 0.5, colour="#1D4ED8" if k < 2 else "#9CA3AF", text="new" if k < 2 else "a copy")
    c.segment((0.3, 2.5), (9.1, 2.5), width=1.1)
    words(c, 9.35, 2.5, "added", pos="right", colour="mutedtext")
    words(c, 6.73, 0.6, "Any two of the three lines give the third one.")
