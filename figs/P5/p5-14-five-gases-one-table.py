"""P5, Chapter 14, fig:unk-five-table. The five bottles, their witnesses and their names."""

from _p5_14 import FULL, figure, page, say, says, table

H = 2.2


@figure("p5-14-five-gases-one-table", size=(FULL, H), kind="drawing",
        alt="A table with five rows. A: place 2143, teeth 3.8, no needle, carbon monoxide. B: 931 and 966, teeth about 19, two needles, ammonia. C: 668 and 2349, teeth 1.6, a needle at 668, carbon dioxide. D: 1306 and 3017, teeth 9 to 11, two needles, methane. E: nothing in infrared light, 2330 in Raman light, strong teeth 15.8, nitrogen.")
def draw(c):
    page(c, FULL, H)
    body = (("A", "2143", "3.8", "none", "carbon monoxide"), ("B", "931 and 966", "18 to 20", "two, side by side", "ammonia"),
            ("C", "668 and 2349", "1.6", "only at 668", "carbon dioxide"), ("D", "1306 and 3017", "9 to 11", "one in each band", "methane"),
            ("E", "Raman light: 2330", "15.8, strong ones", "none", "nitrogen"))
    table(c, (0.1, 1.1, 4.4, 7.4, 10.6), 5.05, ("", "places", "teeth", "needle", "the gas"), body, step=0.72)
    says(c, 13.3, 0.25, "measured, rounded; all numbers in cm⁻¹")
