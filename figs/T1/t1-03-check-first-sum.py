"""T1, Chapter 3, Section 3, check question. Three boxes: where is the tie?"""

from _t1 import page, words
from _t1_03 import unit

from chb.figlib import FULL, figure

H = 3.3


@figure("t1-03-check-first-sum", size=(FULL, H), kind="drawing",
        alt="Three boxes. A, dry: wood comes in with 100 kg and 50 percent of water, wood leaves with 20 percent of water, and water leaves at the top. B, part: 100 kg of salt water with 10 percent of salt come in, and two streams leave, one with 1 percent and one with 25 percent of salt. C, mix: 10 kg of salt water with 25 percent of salt and a stream of pure water come in, and salt water with 5 percent leaves.")
def way(c):
    page(c, FULL, H)
    unit(c, 3.25, 6.0, "dry", [["100 kg", "50 percent", "of water"]], [["wood", "20 percent", "of water"]], up="water")
    unit(c, 10.25, 6.0, "part", [["100 kg", "10 percent", "of salt"]], [["1 percent"], ["25 percent", "of salt"]])
    unit(c, 6.6, 1.9, "mix", [["10 kg, 25 percent of salt"], ["pure water"]], [["5 percent of salt"]], reach=4.0)
    for x, y, t in ((0.4, 7.7, "A"), (7.4, 7.7, "B"), (0.4, 3.3, "C")):
        words(c, x, y, t, size="large")
