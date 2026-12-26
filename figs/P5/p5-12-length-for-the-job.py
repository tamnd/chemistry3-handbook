"""P5, Chapter 12, fig:ftr-job. Four jobs and what they cost."""

from _p5_10 import FULL, W, figure, page, says, table

H = 2.75
JOBS = ((["bands of", "a liquid"], 4), (["teeth of carbon", "monoxide"], 1), (["twins of hydrogen", "chloride"], 0.5), (["the width of a line", "at normal pressure"], 0.05))


@figure("p5-12-length-for-the-job", size=(FULL, H), kind="drawing",
        alt="A table with four rows. Bands of a liquid: resolution 4, way of the light 0.25 centimetres, the mirror goes 1.25 millimetres, 3950 readings. Teeth of carbon monoxide: 1, 1 centimetre, 5 millimetres, 15,800. Twins of hydrogen chloride: 0.5, 2 centimetres, 10 millimetres, 31,600. The width of a line at normal pressure: 0.05, 20 centimetres, 100 millimetres, 316,000.")
def draw(c):
    page(c, FULL, H)
    rows = [["job", ["resolution,", "cm⁻¹"], ["difference of", "the ways, cm"], ["the mirror", "goes, mm"], "readings"]]
    for words, r in JOBS:
        n = 15798 / r
        n = round(n, -1) if n < 1e4 else round(n, -2) if n < 1e5 else round(n, -3)
        rows.append([words, f"{r:g}", f"{1 / r:g}", f"{5 / r:g}", f"{n:,.0f}"])
    table(c, 0.3, H * 2.54 - 0.15, (4.1, 2.2, 2.5, 2.1, 1.95), rows, h=[1.1] + [1.15] * 4, align="lcccr")
    says(c, W - 0.3, 0.4, "calculated")
