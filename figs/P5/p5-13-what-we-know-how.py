"""P5, Chapter 13, fig:sky-how-we-know. Seven sentences, what stands behind them, and what could turn them over."""

from _p5_13 import FULL, STRUT, figure, page, say, says

from chb.figlib.table import Table

H = 2.75


@figure("p5-13-what-we-know-how", size=(FULL, H), kind="drawing",
        alt="A table with seven sentences, the hardest at the top. Carbon dioxide takes light at 667: laboratory, many times. The first line of carbon monoxide has 115.271 gigahertz: laboratory. The light at 667 is that of 226 kelvin: one satellite. The gas comes with 200 kilometres in a second: the shift of a line. The cloud has 10 kelvin: a ratio of lines and two conditions. The light starts at 24 kilometres: a small model. The galaxy M82 has gas of 500 kelvin: a large model.")
def draw(c):
    page(c, FULL, H)
    rows = [["CO₂ takes light at 667 cm⁻¹", "laboratories, many times", "nearly nothing"],
            ["CO has a line at 115.271 GHz", "laboratories, many times", "nearly nothing"],
            ["the light at 667 is as of 226 K", "a satellite, a warm black body", "a wrong scale"],
            ["this gas comes with 200 km/s", "the shift of a line", "a line of another gas"],
            ["this cloud has 10 K", "a ratio of two lines", "a thick or a mixed cloud"],
            ["the light starts at 24 km", "a small model, one gas", "water, clouds, another day"],
            ["M82 has gas of 500 K", "a large model, ten lines", "another model"]]
    Table(c, [[STRUT + w for w in r] for r in rows], head=[STRUT + w for w in ("the sentence", "what stands behind it", "what could turn it over")],
          widths=[4.7, 4.4, 3.8], height=0.66, at=(0.2, 6.75), align=["left", "left", "left"])
    say(c, 0.3, 0.4, "from the surest down to the least sure", size="small", color="mutedtext")
    says(c, 13.2, 0.4, "drawn")
