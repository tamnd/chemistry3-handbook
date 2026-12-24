"""A2, Chapter 11, fig:noe-dimethyl. Three phenols with two CH3 groups."""

from _a2_11 import FULL, figure, frames, page, ring, words


@figure("a2-11-problem-dimethyl", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="Three rings with the OH on top. In 2,4-dimethylphenol the CH3 groups are on the corner beside the OH and on the corner opposite it, in "
            "2,5-dimethylphenol on the corner beside it and the one opposite that, and in 3,4-dimethylphenol on two corners side by side.")
def three(c):
    page(c, FULL, 1.9)
    names = ("2-4-dimethylphenol", "2-5-dimethylphenol", "3-4-dimethylphenol")
    for (x, _, _), name in zip(frames(c, [""] * 3, 4.7), names, strict=True):
        ring(c, name, x, 2.65, 0.68, middle="all")
        words(c, x, 0.45, name.replace("-", ",", 1))
