"""F4, Chapter 5, fig:ske-problem-same. Eight skeletons of C6H14, of which some are the same molecule."""

from _f4_skel_eight import EIGHT, MARK, draw, page

from chb.figlib import FULL, figure


@figure("f4-05-problem-same-molecule", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Eight skeletons with the letters A to H, each with six carbons and no letter for an atom. A and D are chains without a branch, "
            "one stretched and one with a bend. The others have one branch or two, and they stand in different directions.")
def problem_same_molecule(c):
    page(c, FULL, 2.5)
    for k, sign in enumerate(EIGHT):
        x, y = 1.95 + 3.3 * (k % 4), 5.05 if k < 4 else 1.75
        draw(c, sign, (x, y))
        c.text((x - 1.45, y + 0.85), rf"\strut \textbf{{{sign}}}", color=MARK)
