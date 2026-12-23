"""S1, Back matter, fig:s1-words-4. Two cans, a fair test and a new job."""

from _s1 import bowl, sieve
from _s1_00 import Art, grid
from _s1_07 import can
from _s1_10 import arrow
from _s1_11 import news, paper_roll

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = ("steel", "aluminium", "fair test", "use again")


@figure("s1-99-words-4", size=(FULL, 1.5), kind="drawing",
        alt="Four cards with a picture and words. Steel: a can with straight sides and a square sign. Aluminium: a can with a narrow top and a round sign. Fair test: two equal bowls with two "
            "equal sieves, and only the cloth in them is different. Use again: an arrow goes from an old newspaper to a roll of paper.")
def words_4(c):
    for k, ((x0, y0, x1, _), a) in enumerate(grid(c, 4, 4, 1.5, words=WORDS)):
        x = (x0 + x1) / 2
        if k < 2:
            can(a.sub((0, 0.15), 0.9), ("steel", "aluminium")[k])
        elif k == 2:
            for dx, m in ((-0.88, "cloth"), (0.55, "wool")):
                b = Art(c, (x + dx, y0 + 1.25), 0.4)
                bowl(b, 0.2)
                sieve(b, m)
        else:
            news(Art(c, (x - 0.92, y0 + 1.05), 0.6))
            arrow(c, (x - 0.32, y0 + 1.75), (x + 0.14, y0 + 1.75))
            paper_roll(Art(c, (x + 0.7, y0 + 1.7), 0.34))
