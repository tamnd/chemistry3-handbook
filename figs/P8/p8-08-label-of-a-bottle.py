"""P8, Chapter 8: an invented label of a washing-up liquid, and the job of each line."""

from _p8_08 import FULL, HEAD, METAL, WATER, figure, page, rect, says, tint, words

LINES = [(["Washing-up liquid, 500 mL"], ["for plates, by hand"], False),
         ([r"15 \% or over but less than 30 \%:", "anionic surfactants"], ["takes hold of the fat,", "makes the foam"], True),
         ([r"less than 5 \%:", "nonionic surfactants"], ["stands between the others,", "and calcium cannot hold it"], True),
         (["perfume, preservation agent"], ["smell; keeps small life", "out of the bottle"], False)]


@figure("p8-08-label-of-a-bottle", size=(FULL, 2.9), kind="drawing",
        alt="An invented label with four lines, and beside each line its job. Washing-up liquid, 500 millilitres: for plates, by hand. 15 "
            "percent or over but less than 30 percent anionic surfactants: takes hold of the fat and makes the foam. Less than 5 percent "
            "nonionic surfactants: stands between the others, and calcium cannot hold it. Perfume and preservation agent: smell, and it "
            "keeps small life out of the bottle.")
def label(c):
    page(c, FULL, 2.9)
    c.rounded_rect(0.2, 0.75, 7.0, 7.1, 0.35, color=METAL, width=1.6, fill=tint(WATER, 0.93))
    for k, (what, job, strong) in enumerate(LINES):
        y = 6.35 - 1.55 * k
        if strong:
            rect(c, 0.45, y - 0.62, 6.75, y + 0.62, HEAD, 1.0, tint(HEAD, 0.92))
        words(c, 0.6, y, what, pos="right", gap=0)
        c.arrow((7.15, y), (8.35, y), color=METAL, width=1.0)
        words(c, 8.5, y, job, pos="right", gap=0)
    says(c, 13.3, 0.35, "invented by us")
