"""O1, Chapter 6, fig:mir-mix-diol. The three best turn angles of meso- and of (R,R)-butane-2,3-diol."""

from _o1_05 import CH3, H as HY, circle
from _o1_06 import named, page, words

from chb.figlib import FULL, figure

H = 3.3
OH = ("O", 1)
# each group with the clock, from the front; the letters of the two centres are checked with a model in space
ROWS = (("(2R,3S), meso", (CH3, OH, HY), (CH3, OH, HY), ((60, "OH near, a hand"), (180, "OH far, no hand"), (300, "OH near, the other hand"))),
        ("(2R,3R)", (CH3, HY, OH), (CH3, OH, HY), ((60, "OH near"), (180, "OH near"), (300, "OH far"))))


def between(front, back, angle, what):
    """The angle on the page between the group `what` of the front and that of the back, from 0 to 180 degrees."""
    a = (angle + 120 * back.index(what) - 120 * front.index(what)) % 360
    return min(a, 360 - a)


for _, one, two, forms in ROWS:
    for angle, say in forms:
        assert ("near" in say) == (between(one, two, angle, OH) == 60)


@figure("o1-06-mixed-answer-diol", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six circles along the bond between the two centres. Upper row, the meso form: at 60 and 300 degrees between the methyl groups the OH "
            "groups are near, and the two circles are mirror images; at 180 degrees each group stands opposite its twin. Lower row, the (2R,3R) form: "
            "the OH groups are near at 60 and at 180 degrees and far at 300.")
def diol(c):
    page(c, FULL, H)
    for i, (name, one, two, forms) in enumerate(ROWS):
        y = 6.55 - 4.2 * i
        left, tail = name.split(")")
        words(c, 1.35, y + 0.2, named(left[1:]), "accent")
        if tail:
            words(c, 1.35, y - 0.35, r"\emph{meso}", "accent")
        for k, (angle, say) in enumerate(forms):
            x = 4.4 + 3.6 * k
            circle(c, (x, y), one, two, angle, r=0.45, reach=1.0)
            words(c, x, y - 1.7, say, size="footnotesize")
