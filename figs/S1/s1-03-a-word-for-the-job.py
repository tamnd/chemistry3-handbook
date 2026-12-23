"""S1, Chapter 3, fig:fee-a-word-for-the-job. Three jobs, each with the right word and the wrong one. The moving figure shows one of them at a time."""

from _s1 import card, page
from _s1_03 import job

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = (("soft", "hard", "stretchy"), ("hard", "soft", "stiff"))


@figure("s1-03-a-word-for-the-job", size=(FULL, 3.25), kind="drawing",
        alt="Six cards in two rows. In the first row Teddy lies in bed on a soft pillow of cloth and smiles, he sits on a hard chair of wood and smiles, and a stretchy sock sits on a foot. In the second row he lies on a "
            "hard pillow of stone and is sad, a soft chair of cushions folds up under him, and a foot does not go into a stiff sock of wood.")
def a_word_for_the_job(c):
    page(c, FULL, 3.25)
    for r in (0, 1):
        for k in range(3):
            x, y = 0.05 + 4.5 * k, 4.17 - 4.12 * r
            card(c, x, y, x + 4.36, y + 4.02, WORDS[r][k], fill="#FFF6E3")
            job(c, (x + 2.18, y + 0.88), k, r == 0, 0.86)
