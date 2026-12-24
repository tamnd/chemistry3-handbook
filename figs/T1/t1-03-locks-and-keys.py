"""T1, Chapter 3, Section 4. Locks are unknown numbers, keys are new equations. Moves in the web version."""

from _t1 import page, words
from _t1_02 import card
from _t1_03 import key, lock

from chb.figlib import FULL, figure

H = 2.6
CASES = ((2, 2, "one answer"), (3, 2, "a number is missing"), (1, 2, "one key too many"))
assert [a - b for a, b, _ in CASES] == [0, 1, -1]


@figure("t1-03-locks-and-keys", size=(FULL, H), kind="drawing",
        alt="Three cards. Left: two open locks, each with a key beside it, 2 minus 2 is 0, one answer. Middle: three locks, two of them open with a key and one closed without a key, 3 minus 2 is 1, a number is missing. Right: one open lock with a key, and a second key without a lock, 1 minus 2 is minus 1, one key too many.")
def way(c):
    page(c, FULL, H)
    for k, (locks, keys, text) in enumerate(CASES):
        x0 = 0.15 + 4.45 * k
        card(c, x0, 0.15, x0 + 4.25, 6.45)
        for i in range(3):
            y = 5.55 - 1.2 * i
            if i < locks:
                lock(c, x0 + 3.1, y - 0.1, 0.42, open_=i < keys, colour="#15803D" if i < keys else "#6B7280")
            if i < keys:
                key(c, x0 + 0.8, y - 0.05, 0.5)
        words(c, x0 + 2.12, 1.55, f"${locks}-{keys}={locks - keys}$", size="large")
        words(c, x0 + 2.12, 0.7, text)
