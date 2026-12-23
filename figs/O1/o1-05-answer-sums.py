"""O1, Chapter 5, fig:trn-answer-sums. The six stops of 2-methylbutane about its middle bond, with their sums."""

from _o1_05 import CH3, GAUCHE, H, circle, hidden_pairs, page, words

from chb.figlib import FULL, figure

HIGH = 3.4
FRONT, BACK = (CH3, CH3, H), (CH3, H, H)
HILLS = [hidden_pairs(FRONT, BACK, k)[1] for k in range(3)]
VALLEYS = [2 * GAUCHE, GAUCHE, GAUCHE]                    # at 60, 180 and 300 degrees: the gauche pairs of CH3 and CH3
assert [round(v + 1e-9, 1) for v in HILLS] == [20.8, 20.8, 17.8]


@figure("o1-05-answer-sums", size=(FULL, HIGH), aspect="auto", kind="drawing",
        alt="Six Newman circles of 2-methylbutane. The eclipsed ones at 0, 120 and 240 degrees have the sums 20.8, 20.8 and 17.8 kilojoules per mole. The staggered "
            "ones at 60, 180 and 300 degrees have 7.6, 3.8 and 3.8.")
def answer_sums(c):
    page(c, FULL, HIGH)
    for k in range(6):
        x, y = 2.2 + 4.5 * (k % 3), 6.65 - 4.2 * (k // 3)
        angle = 120 * (k % 3) + (60 if k > 2 else 0)
        value = VALLEYS[k % 3] if k > 2 else HILLS[k % 3]
        circle(c, (x, y), FRONT, BACK, angle, 0.55, 1.2)
        words(c, x, y - 1.95, rf"${angle}^\circ$: {value + 1e-9:.1f}")
