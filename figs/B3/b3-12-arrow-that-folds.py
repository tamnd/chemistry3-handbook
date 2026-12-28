"""B3, Chapter 12, fig:pcr-folds. The left primer of Table H with a stem of three pairs, and an invented word with a stem of seven."""

import itertools
import math

from _b3 import GREY
from _b3_01 import words
from _b3_12 import page, tile
from _b3_numbers import PARTNER, TO_THE_LEFT
from chb.figlib import FULL, figure

BAD = "GCATTGTTCCACAATGCCAC"
GAP, STEP = 0.9, 0.47


def loop(n):
    """The radius of a ring with n letters of the loop and the two letters of the last pair."""
    low, high = 0.45, 3.0
    for _ in range(60):
        r = (low + high) / 2
        a = 2 * (n + 1) * math.asin(min(1, STEP / 2 / r)) + 2 * math.asin(min(1, GAP / 2 / r))
        low, high = (r, high) if a > 2 * math.pi else (low, r)
    return r


def fold(c, x, y, text, first, stem, n):
    """The stem begins with letter first (counted from 0), has stem pairs and a loop of n letters. (x, y) is the middle of its lowest pair."""
    where = {}
    for k in range(stem):
        i, j = first + k, first + 2 * stem + n - 1 - k
        if PARTNER[text[i]] != text[j]:
            raise ValueError(f"{text[i]} and {text[j]} are no pair")
        where[i], where[j] = (x - GAP / 2, y + STEP * k), (x + GAP / 2, y + STEP * k)
        for d in range(3 if text[i] in "GC" else 2):
            v = y + STEP * k + 0.075 * (d - (1 if text[i] in "GC" else 0.5))
            c.segment((x - GAP / 2, v), (x + GAP / 2, v), color="#94A3B8", width=0.8)
    r, top = loop(n), y + STEP * (stem - 1)
    middle, a0 = top + math.sqrt(r * r - GAP * GAP / 4), math.asin(GAP / 2 / r)
    one = 2 * math.asin(STEP / 2 / r)
    for k in range(n):
        a = math.pi + a0 + (k + 1) * one              # from the left end of the last pair round the top
        where[first + stem + k] = (x + r * math.sin(a), middle + r * math.cos(a))
    for k in range(first):
        where[first - 1 - k] = (x - GAP / 2 - 0.42 * (k + 1), y - 0.24 * (k + 1))
    last = first + 2 * stem + n
    for k in range(len(text) - last):
        where[last + k] = (x + GAP / 2 + 0.42 * (k + 1), y - 0.24 * (k + 1))
    for a, b in itertools.pairwise(range(len(text))):
        c.segment(where[a], where[b], color="#475569", width=1.2)
    for k, a in enumerate(text):
        tile(c, *where[k], a, 0.34)
    c.text((where[0][0] - 0.2, where[0][1]), r"$5^\prime$", pos="left", gap=1)
    e = where[len(text) - 1]
    c.text((e[0] + 0.2, e[1]), r"$3^\prime$", pos="right", gap=1)


@figure("b3-12-arrow-that-folds", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Two strands folded like hairpins, letter by letter. On the left the good primer: AGC pairs with GCT, four letters make the loop, and five letters at the 3 prime end are free. On the right the bad one: GCATTGT pairs with ACAATGC, three letters make the loop, and only three letters at the 3 prime end are free.")
def folds(c):
    page(c, FULL, 2.75)
    fold(c, 3.5, 2.3, TO_THE_LEFT[0], 4, 3, 4)
    fold(c, 9.8, 2.3, BAD, 0, 7, 3)
    words(c, 3.5, 6.55, "the good one")
    words(c, 9.8, 6.55, "the bad one")
    words(c, 3.5, 0.75, "57 °C: one in thirty is folded", colour=GREY)
    words(c, 9.8, 0.75, "57 °C: about one half is folded", colour=GREY)
