"""O3, back matter: the summary of an invented paper, and the ten places where a question belongs."""

from _o3_14_draw import FULL, GREY, OUT, figure, model, page, tint, words

ROWS = (("mechanisms", "in one step, or with a hidden ion", "are two on the table?"),
        ("the test", "both were tried on our data", "could it come out differently?"),
        ("rate law", r"rate $= k\,[\mathrm{A}]$", "what does it leave open?"),
        ("range", "[A] from 0.10 to 0.30 mol/L", "how many powers of ten?"),
        ("slope", r"$\rho = -2.1$, four points", "with which error?"),
        ("ruler", r"$\sigma^+$ gave the better line", "why this one?"),
        ("heavy atom", r"$k_\mathrm{H}/k_\mathrm{D} = 1.1$", "which step does it see?"),
        ("products", "80 to 20 after one night", "could they change over?"),
        ("hidden ion", "seen in the spectrum", "on the way, or a dead end?"),
        ("place", "ethanol; computed in a vacuum", "is it the same place?"))


@figure("o3-00-ten-questions", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A sheet of paper on the left has the summary of an invented paper in ten lines: two mechanisms, the test, the rate law, the "
            "range of concentrations, a slope of -2.1 from four points, the ruler, an isotope effect of 1.1, a ratio of products after "
            "one night, a hidden ion that was seen, and the place of the measurement. From each line a dashed way goes to a numbered "
            "question on the right.")
def ten_questions(c):
    page(c, FULL, 3.4)
    c.polygon([(0.1, 0.15), (7.7, 0.15), (7.7, 8.5), (0.1, 8.5)], fill="white", color=GREY, width=1.0)
    c.polygon([(0.1, 7.8), (7.7, 7.8), (7.7, 8.5), (0.1, 8.5)], fill=tint(GREY, 0.86), color=None)
    words(c, 0.3, 8.15, "Mechanism of a reaction", pos="right")
    model(c, 7.5, 8.15)
    for k, (name, text, ask) in enumerate(ROWS):
        y = 7.4 - 0.76 * k
        words(c, 0.3, y, name, "mutedtext", "right")
        words(c, 2.35, y, text, pos="right")
        if k:
            c.segment((0.3, y + 0.38), (7.5, y + 0.38), color="muted", width=0.4)
        c.segment((7.8, y), (8.1, y), color=OUT, width=0.9, dash="dashed")
        c.circle((8.4, y), 0.24, fill="white", color=OUT, width=1.1)
        words(c, 8.4, y, str(k + 1), OUT)
        words(c, 8.75, y, ask, pos="right")
