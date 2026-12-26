"""O3, Chapter 3: problem six pairs."""

from _o3_03_draw import FULL, page, BEHIND, end, FRONT, words, figure


@figure("o3-03-problem-six-pairs", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Ethane from the end in the gap form. The front hydrogen atoms are 1 at the top, 2 at the lower right and 3 at "
            "the lower left. The back ones are 4 at the bottom, 5 at the upper left and 6 at the upper right.")
def problem_six_pairs(c):
    page(c, FULL, 2.2)
    end(c, 6.8, 2.8, 60, front=("$\\mathrm{H_1}$", "$\\mathrm{H_2}$", "$\\mathrm{H_3}$"), back=("$\\mathrm{H_6}$", "$\\mathrm{H_4}$", "$\\mathrm{H_5}$"), r=0.75, reach=2.0)
    words(c, 9.6, 3.6, "dark: front", FRONT, pos="right")
    words(c, 9.6, 3.1, "grey: back", BEHIND, pos="right")
