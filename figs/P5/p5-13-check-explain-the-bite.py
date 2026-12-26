"""P5, Chapter 13, fig:sky-check-sentences. Four people explain the bite."""

from _p5_13 import FULL, STRUT, figure, page, says

from chb.figlib.table import Table

H = 1.75


@figure("p5-13-check-explain-the-bite", size=(FULL, H), kind="drawing",
        alt="A table with four sentences. A: Carbon dioxide throws the heat back to the ground. B: At 667 no light leaves the Earth. C: At 667 the light comes from high, cold air, so it is weak. D: Each floor of air takes light and sends light of its own.")
def draw(c):
    page(c, FULL, H)
    rows = [["A", "Carbon dioxide throws the heat back to the ground."], ["B", "At 667 cm⁻¹ no light leaves the Earth."],
            ["C", "At 667 cm⁻¹ the light comes from high, cold air. So it is weak."], ["D", "Each floor of air takes light and sends light of its own."]]
    Table(c, [[STRUT + w for w in r] for r in rows], head=[STRUT + "who", STRUT + "what this person says about the bite"], widths=[1.4, 11.4], height=0.62, at=(0.2, 4.2), align=["center", "left"])
    says(c, 13.2, 0.35, "invented")
