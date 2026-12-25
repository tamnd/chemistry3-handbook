"""P5, Chapter 12, fig:ftr-settings. What stands under a spectrum, and what follows from it."""

from _p5_10 import FULL, W, bold, figure, frame, page, say, says, table

H = 3.4


@figure("p5-12-settings-under-a-spectrum", size=(FULL, H), kind="drawing",
        alt="Above, a frame with the caption of an invented spectrum: carbon monoxide, way of the gas 10 centimetres, resolution 0.5, soft end, 32 scans, empty beam five minutes before. Below, a table with five rows that says what follows from each entry.")
def draw(c):
    page(c, FULL, H)
    top = H * 2.54 - 0.15
    frame(c, 0.3, top - 1.35, W - 0.3, top, fill="#F8FAFC")
    say(c, 0.55, top - 0.42, ["Resolution 0.5 cm⁻¹, soft end. 32 scans, each for the sample and for the empty beam.", "Empty beam five minutes before. Highest band: absorbance 0.8."], pos="right", lead=0.5)
    rows = [[bold("what it says"), bold("what you can conclude")],
            ["resolution 0.5 cm⁻¹", "lines nearer than that show as one, and no line is drawn thinner"],
            ["soft end", "no ears: a small line beside a large one is real"],
            ["32 scans", "half the noise of 8 scans, so look at a stretch without bands"],
            ["empty beam before", "little left of the water and carbon dioxide of the room"],
            ["highest band 0.8", "not black, so the heights can be compared"]]
    table(c, 0.3, top - 1.6, (3.7, W - 0.6 - 3.7), rows, h=0.93)
    says(c, W - 0.3, 0.38, "invented")
