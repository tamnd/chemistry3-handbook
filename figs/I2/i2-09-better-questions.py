"""I2, Chapter 9, fig:hsb-better. Four questions that a measurement can answer."""

from _i2_09 import HARD, METAL, STRUT, STEP, page, tint

from chb.figlib import FULL, figure

ROWS = (("Which partner of the same metal is better?", "Fe(III): fluoride, 36,000 times"), ("Is it the heat or the freedom?", "Al(III) with fluoride: the freedom"),
        ("In which liquid?", "Zn(II) with iodide: 0.03 or 30,000"), ("What does one exchange give?", "Hg(II), I for Cl: 34.9 kJ/mol"))


@figure("i2-09-better-questions", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Four rows with a question and an example. Which partner of the same metal is better? Iron(III): fluoride, 36,000 times. Is it the heat or the freedom? Aluminium with "
            "fluoride: the freedom. In which liquid? Zinc with iodide: 0.03 or 30,000. What does one exchange give? Mercury, iodide for chloride: 34.9 kilojoules per mole.")
def better(c):
    page(c, FULL, 1.85)
    assert 35000 < 10 ** -STEP["Fe3+"] < 37000 and round(10**-1.52, 2) == 0.03 and 3.0e4 < 10**4.5 < 3.3e4
    for k, (q, example) in enumerate(ROWS):
        y = 4.1 - 1.12 * k
        c.rounded_rect(0.1, y - 0.47, 13.36, y + 0.47, 0.08, color="light", width=0.8, fill="white" if k % 2 else tint(METAL, 0.93))
        c.circle((0.6, y), 0.27, fill=HARD, color=HARD)
        c.text((0.6, y), r"\textbf{" + str(k + 1) + "}", gap=0, color="white")
        c.text((1.05, y), STRUT + q, pos="right", gap=0)
        c.text((8.0, y), STRUT + example, pos="right", gap=0, color=HARD)
