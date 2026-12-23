"""S13, Chapter 4, fig:iso-check-how-many-times. A check question: how many of the light atoms bring each balance to level?"""

from _s13 import page
from _s13_04 import HEAVY, LIGHT, balance

from chb.figlib import FULL, figure

PAIRS = (("24", "12", 2), ("20", "4", 5), ("28", "7", 4), ("35", "4", None))
for _big, _small, _n in PAIRS:
    assert (int(_big) % int(_small) == 0) == (_n is not None) and (_n is None or int(_big) == _n * int(_small))
assert 8 * 4 < 35 < 9 * 4


@figure("s13-04-check-how-many-times", size=(FULL, 1.85), kind="drawing",
        alt="Four balances with the letters a to d. In a an atom with the mass number 24 is on the left pan and one with 12 on the right. In b "
            "it is 20 against 4, in c 28 against 7, and in d 35 against 4. On each balance the left pan is down.")
def four(c):
    page(c, FULL, 1.85)
    for k, (big, small, _) in enumerate(PAIRS):
        x = 1.75 + 3.32 * k
        balance(c, x, 0.95, [(HEAVY, big, 0.38)], [(LIGHT, small, 0.26)], tilt=12, arm=0.95, drop=1.2, height=2.6, pan=1.0)
        c.text((x, 0.45), f"({'abcd'[k]})", pos="center")
