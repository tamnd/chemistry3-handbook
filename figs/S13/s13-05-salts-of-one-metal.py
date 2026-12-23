"""S13, Chapter 5, fig:fla-salts-of-one-metal. A test with six drawn flames: one metal with three partners, one partner with three metals."""

from _s13 import page
from _s13_05 import FLAME, burner, flame

from chb.figlib import FULL, figure

LEFT = (("sodium", "chloride", "Na"), ("sodium", "sulfate", "Na"), ("sodium", "carbonate", "Na"))
RIGHT = (("lithium", "chloride", "Li"), ("sodium", "chloride", "Na"), ("potassium", "chloride", "K"))


@figure("s13-05-salts-of-one-metal", size=(FULL, 2.75), kind="drawing",
        alt="Six drawn flames in two groups. On the left the same metal has three partners: sodium chloride, sodium sulfate and sodium carbonate all give a yellow flame. On the right the same partner "
            "has three metals: lithium chloride gives crimson, sodium chloride yellow and potassium chloride lilac.")
def test(c):
    page(c, FULL, 2.75)
    for x0, head, row, words in ((0.0, "one metal, three partners", LEFT, ("yellow", "yellow", "yellow")), (6.8, "three metals, one partner", RIGHT, ("crimson", "yellow", "lilac"))):
        c.rounded_rect(x0 + 0.05, 0.1, x0 + 6.6, 6.2, 0.15, color="muted", width=0.7)
        c.text((x0 + 3.32, 6.55), r"\strut " + head, gap=0)
        for k, (metal, partner, el) in enumerate(row):
            x = x0 + 1.2 + 2.13 * k
            burner(c, x, 2.95, h=0.75)
            flame(c, x, 2.95, 0.85, FLAME["gas"], w=0.26)
            flame(c, x, 3.55, 2.0, FLAME[el])
            c.text((x, 5.85), r"\strut " + words[k], gap=0)
            c.text((x, 1.35), r"\strut \textbf{" + metal + "}", gap=0)
            c.text((x, 0.9), r"\strut " + partner, gap=0)
            c.label((x, 0.45), el, pos="center", color="mutedtext", math=False, size="footnotesize")
