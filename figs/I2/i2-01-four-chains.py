"""I2, Chapter 1, fig:wer-four-chains. Take ammonia away from the short arms, one after the other."""

from _i2_01 import INSIDE, OUTSIDE, chain, loose, page, panel

from chb.figlib import FULL, figure

COLOURS = "real"
STEPS = ((1, 1, 4), (0, 1, 4), (0, 0, 4), (0, 0, 3))
WORDS = {6: "six ammonia", 5: "five ammonia", 4: "four ammonia", 3: "three ammonia"}


@figure("i2-01-four-chains", size=(FULL, 3.45), aspect="auto", kind="structure",
        alt="Four chains of cobalt. With six ammonia the arms have one, one and four, and all three chlorines are loose. With five, one chlorine "
            "sits on the metal and two are loose. With four, two sit on the metal and one is loose. With three ammonia in one arm, two "
            "sit on the metal and one is loose. Loose is brown, tight is blue.")
def four_chains(c):
    page(c, FULL, 3.45)
    for k, arms in enumerate(STEPS):
        x, y = 0.1 + 6.73 * (k % 2), 4.5 - 4.35 * (k // 2)
        panel(c, x, y, x + 6.53, y + 4.2)
        ends = chain(c, x + 0.75, y + 2.1, "Co", ("Cl",) * 3, arms, step=0.83, r=0.33, rm=0.34)
        n = loose(arms)
        assert n == [3, 2, 1, 1][k] and len(ends) == 3
        c.text((x + 6.3, y + 3.8), WORDS[sum(arms)], pos="left", gap=0)
        c.text((x + 6.3, y + 0.95), rf"\strut {n} loose", pos="left", gap=0, color=OUTSIDE)
        c.text((x + 6.3, y + 0.4), rf"\strut {3 - n} tight", pos="left", gap=0, color=INSIDE)
