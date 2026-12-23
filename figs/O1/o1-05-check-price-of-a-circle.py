"""O1, Chapter 5, fig:trn-check-price. Three circles with a hidden shape: which sum of prices belongs to which?"""

from _o1_05 import CH3, H, HH, MH, MM, circle, hidden_pairs, page, words

from chb.figlib import WIDE, figure

COLOURS = "real"
HIGH = 1.7
CIRCLES = (((CH3, CH3, H), (CH3, H, H)), ((CH3, H, H), (H, H, H)), ((CH3, CH3, H), (H, H, CH3)))
SUMS = (MM + MH + HH, MH + 2 * HH, 3 * MH)
for (front, back), want in zip(CIRCLES, SUMS, strict=True):
    assert abs(hidden_pairs(front, back, 0)[1] - want) < 1e-9
assert [round(s, 1) for s in SUMS] == [20.8, 14.3, 17.8] or [round(s, 1) for s in SUMS] == [20.8, 14.2, 17.8]


@figure("o1-05-check-price-of-a-circle", size=(WIDE, HIGH), aspect="auto", kind="drawing",
        alt="Three Newman circles, A, B and C, in which the back groups hide behind the front groups. In A, CH3 hides CH3, CH3 "
            "hides H and H hides H. In B, CH3 hides H and two H hide two H. In C, two CH3 each hide an H and an H hides a CH3.")
def check_price(c):
    page(c, WIDE, HIGH)
    for k, (front, back) in enumerate(CIRCLES):
        o = (1.85 + 3.55 * k, 2.35)
        circle(c, o, front, back, 0, r=0.4, reach=0.95)
        words(c, o[0], 0.4, rf"\textbf{{{'ABC'[k]}}}")
