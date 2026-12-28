"""A3, back matter: an invented report, and the ten places where a question belongs."""

from _a3_14 import DISTURB, INK, METAL, WRONG, model, page, rect, tint, words
from chb.figlib import FULL, figure

ROWS = (("asked for by", "a shop that sells tea", 1, "for which act?"),
        ("sample", "green tea, one packet", 2, "what does it stand for?"),
        ("way", "hot water, then a filter", 3, "what was lost, what came in?"),
        ("blank", "clean", 4, "did it go the whole way?"),
        ("instrument", "liquid column, light of 273 nm", 5, "who else answers there?"),
        ("standards", "5, 20, 50 and 100 mg/L", 6, "is the reading between them?"),
        ("caffeine", r"$28.4 \pm 0.3$ mg in 1 g of tea", 7, r"$\pm$ what, from which repeats?"),
        ("another substance", "not found", 8, "from which amount on?"),
        ("known sample", r"97 % found, in pure water", 9, "and in tea?"),
        ("judgement", "more than the tea of last year", 10, "more than the doubt?"))


@figure("a3-00-ten-questions", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A sheet of paper on the left has an invented report on the caffeine of a green tea, in ten lines: who asked, the sample, the "
            "way, the blank, the instrument, the standards, the result with its error, another substance that was not found, a known "
            "sample, and a judgement. From each line a dashed way goes to a numbered question on the right.")
def ten_questions(c):
    page(c, FULL, 3.4)
    rect(c, 0.1, 0.15, 7.95, 8.5, "white", INK, 1.0)
    rect(c, 0.1, 7.8, 7.95, 8.5, tint(INK, 0.86), None)
    words(c, 0.3, 8.15, "Report on one sample", pos="right")
    model(c, 7.8, 8.15)
    for k, (name, text, n, ask) in enumerate(ROWS):
        y = 7.4 - 0.76 * k
        words(c, 0.3, y, name, "mutedtext", "right")
        words(c, 3.2, y, text, pos="right")
        if k:
            c.segment((0.3, y + 0.38), (7.75, y + 0.38), color=METAL, width=0.4)
        c.segment((8.0, y), (8.35, y), color=DISTURB, width=0.9, dash="dashed")
        c.circle((8.62, y), 0.24, fill="white", color=WRONG, width=1.1)
        words(c, 8.62, y, str(n), WRONG)
        words(c, 9.0, y, ask, pos="right")
