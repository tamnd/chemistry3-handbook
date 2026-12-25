"""I2, Chapter 10, fig:stb-four-cards, for @exr:stb-two-that-may-meet. Four constants of nickel(II): Bjerrum 1945 and minteq.v4.dat."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, EN, ROWS
from _i2_constants import BETA

from chb.figlib import FULL, figure

H = 2.15
CARDS = (("A", "one ammonia", "2.795", "2 mol/L ammonium salt", "30 °C, 1945"), ("B", "one en", "7.66", "1 mol/L potassium salt", "30 °C, 1945"),
         ("C", "one ammonia", "2.73", "ionic strength 0", "25 °C, a data file"), ("D", "one en", "7.32", "ionic strength 0", "25 °C, a data file"))


@figure("i2-10-problem-four-cards", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four cards. A: one ammonia, log K 2.795, 2 mol/L of an ammonium salt, 30 degrees, 1945. B: one en, 7.66, 1 mol/L of a potassium salt, 30 "
            "degrees, 1945. C: one ammonia, 2.73, ionic strength 0, 25 degrees. D: one en, 7.32, ionic strength 0, 25 degrees.")
def cards(c):
    page(c, FULL, H)
    assert AMMONIA["Ni"][0] == 2.795 and EN["Ni"][0] == 7.66 and ROWS["en"][3] == 7.32 and round(BETA["Ni", "NH3"][0], 2) == 2.73
    for k, (name, words, value, salt, rest) in enumerate(CARDS):
        x, y, hue = 0.2 + 6.65 * (k % 2), 2.85 - 2.65 * (k // 2), "#0E7490" if "ammonia" in words else "#7C3AED"
        c.rounded_rect(x, y, x + 6.35, y + 2.4, 0.14, color=hue, width=1.2, fill="white")
        c.label((x + 0.45, y + 1.95), rf"\mathbf{{{name}}}", pos="center", gap=0)
        c.text((x + 0.85, y + 1.95), STRUT + "nickel(II), " + words, pos="right", gap=0, color=hue)
        c.label((x + 0.3, y + 1.0), rf"\log K_1 = {value}", pos="right", gap=0)
        c.text((x + 6.15, y + 1.15), STRUT + salt, pos="left", gap=0, color="mutedtext")
        c.text((x + 6.15, y + 0.55), STRUT + rest, pos="left", gap=0, color="mutedtext")
