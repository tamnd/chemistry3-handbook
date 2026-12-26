"""P5, Chapter 5, fig:hcl-check-pair. Three pairs of lines, for the check question."""

from _p5_05 import FULL, STRUT, figure, measured_places, page, says

from chb.figlib.table import Table

H = 1.55
PAIRS_ = ((("R", 3), ("P", 4)), (("R", 3), ("P", 5)), (("R", 3), ("R", 4)))


@figure("p5-05-check-which-pair", size=(FULL, H), kind="drawing",
        alt="A table with three pairs of lines. R(3) at 2963.30 and P(4) at 2798.95, difference 164.35. R(3) and P(5) at 2775.77, difference 187.53. R(3) and R(4) at 2981.02, difference 17.72.")
def draw(c):
    page(c, FULL, H)
    at = measured_places()
    rows = []
    for k, (a, b) in enumerate(PAIRS_, start=1):
        rows.append([str(k), STRUT + f"{a[0]}({a[1]}) and {b[0]}({b[1]})", f"{at[a]:.2f}", f"{at[b]:.2f}", f"{abs(at[a] - at[b]):.2f}"])
    assert [r[4] for r in rows] == ["164.35", "187.53", "17.72"], rows
    Table(c, rows, head=["", STRUT + "pair", STRUT + "first line", STRUT + "second line", STRUT + "difference"], widths=[0.9, 3.4, 2.7, 2.7, 2.7], height=0.62, at=(0.5, 3.6))
    says(c, 13.0, 0.4, "measured, in cm⁻¹")
