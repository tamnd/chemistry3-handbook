"""A1, Chapter 14, fig:qua-three-sentences. The same result for a chemist, a judge and a mother. The case is invented."""

from _a1_14 import ANALYTE, INDICATOR, PRODUCT, letter, page, tint, words

from chb.figlib import FULL, figure

FOR = (("the chemist", ANALYTE, ("Nitrate in well water,", "sample of 4 May:", r"\textbf{(38 ± 4) mg/L}, $k=2$.", "Method: colour. The", "control sample was", "inside its limits.")),
       ("the judge", INDICATOR, ("Bottle 17 has been in our", "hands since 4 May, 10:15.", r"It has \textbf{38 mg/L}, between", "34 and 42. This is below", "the limit of 50. The list of", "hands is added.")),
       ("the mother", PRODUCT, (r"\textbf{The water of 4 May is}", r"\textbf{below the limit} of 50.", "We found 38 (34 to 42).", "This says nothing about", "germs. Ask the doctor", "before the baby has any.")))


@figure("a1-14-three-sentences", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three letters. For the chemist: 38 plus or minus 4 milligram in a litre with k equal to 2, method and control sample. For the judge: bottle 17 with its hands, 38, between 34 and 42, below the limit. For the mother: the "
            "water of 4 May is below the limit of 50, we found 38, from 34 to 42, this says nothing about germs, ask the doctor before the baby has any.")
def three(c):
    page(c, FULL, 2.3)
    for k, (who, ink, rows) in enumerate(FOR):
        x = 0.1 + 4.5 * k
        letter(c, x, 0.65, 4.25, 4.75, rows, head="For " + who, step=0.62, colour=ink)
    words(c, (6.73, 0.25), "the number and the range are the same in all three", colour="mutedtext")
