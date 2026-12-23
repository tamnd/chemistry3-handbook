"""E1, Chapter 14, fig:day-standard-path. From a tablet of 1000 mg to a cup with 2 mg."""

from _e1 import page
from _e1_14 import cup, jar, say

from chb.figlib import FULL, figure, tint

STRONG, THIN = tint("#D97706", 0.55), tint("#D97706", 0.85)


@figure("e1-14-standard-from-a-tablet", size=(FULL, 1.75), kind="drawing",
        alt="A tablet of 1000 milligrams goes into a jar with 200 millilitres of water. 5.0 millilitres of it, 25 milligrams, go into a jug with 250 "
            "millilitres. 20 millilitres of that go into a cup: 2.0 milligrams.")
def standard(c):
    assert 1000 / 200 * 5.0 == 25 and abs(25 / 250 * 20 - 2.0) < 1e-12
    page(c, FULL, 1.75)
    c.circle((1.15, 2.6), 0.5, color="ink", width=1.0, fill="white")
    c.segment((0.7, 2.6), (1.6, 2.6), color="ink", width=0.7)
    jar(c, 4.55, 1.9, 1.3, 1.7, 0.66, STRONG, lid=False)
    jar(c, 8.35, 1.9, 1.9, 2.0, 0.7, THIN, lid=False)
    cup(c, 12.1, 1.9, 1.1, 1.3, 0.5, THIN)
    for a, b, words in ((1.9, 3.65, "all of it"), (5.45, 7.15, "5.0 mL"), (9.55, 11.35, "20 mL")):
        c.arrow((a, 2.6), (b, 2.6), width=1.2)
        say(c, (a + b) / 2, 3.0, words)
    for x, one, two in ((1.15, "one tablet", "1000 mg"), (4.55, "200 mL of water", "5.0 mg in 1 mL"), (8.35, "250 mL in all", "0.10 mg in 1 mL"), (12.1, "the standard", "2.0 mg")):
        say(c, x, 1.4, one)
        say(c, x, 0.92, two, "#B45309")
    say(c, 6.73, 0.3, "The colour stands for the amount. The real liquids have none.", "mutedtext")
