"""M1, Chapter 7: lab digits."""

from _m1_07 import page, throws, words

from chb.figlib import FULL, figure


H = 2.15


@figure("m1-07-lab-digits", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A list of 241 digits from 1 to 6 in seven rows, in groups of five. Row 1 begins with 2 5 1 3 1, 4 4 4 6 4.")
def digits(c):
    page(c, FULL, H)
    d, _ = throws()
    assert len(d) == 241
    text = "".join(map(str, d))
    for r in range(0, 241, 40):
        y = 4.95 - 0.74 * (r // 40)
        words(c, 0.75, y, str(r + 1), "mutedtext", "left")
        for g in range(0, 40, 5):
            for j, t in enumerate(text[r + g:min(r + g + 5, r + 40)]):
                words(c, 1.3 + 1.53 * (g // 5) + 0.25 * j, y, t)
