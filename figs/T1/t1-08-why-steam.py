"""T1, Chapter 8, Section 3. What one kilogram gives away: steam, hot water, hot air."""

from _t1 import ENERGY, page, tint, words
from _t1_08 import GREY, WATER, plot, rect
from _t1_numbers import STEAM

from chb.figlib import FULL, figure

H = 2.1
S, W, A = STEAM[100][2], STEAM[100][1] - STEAM[60][1], 1.005 * 40
assert (f"{S + 0.01:.0f}", f"{W:.0f}", f"{A:.0f}") == ("2257", "168", "40")
assert round(S / W) == 13 and round(S / A) == 56


@figure("t1-08-why-steam", size=(FULL, H), kind="graph",
        alt="Three bars in kilojoules for one kilogram. Steam of 100 degrees Celsius that becomes water of 100 degrees: 2257. Water that cools from 100 to 60 degrees: 168. Air that cools from 100 to 60 degrees: 40. The first bar is 13 times as long as the second one and 56 times as long as the third one.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (4.6, 1.25, 12.2, 4.6), (0, 2400), (0, 3), (0, 500, 1000, 1500, 2000), (), "kJ from one kilogram")
    rows = ((["steam of 100 °C becomes", "water of 100 °C"], S, ENERGY, "2257"), (["water cools", "from 100 to 60 °C"], W, WATER, "168"),
            (["air cools", "from 100 to 60 °C"], A, GREY, "40"))
    for k, (name, v, colour, text) in enumerate(rows):
        y = 4.05 - 1.1 * k
        x = at(v, 0)[0]
        rect(c, 4.6, y - 0.32, x, y + 0.32, colour=colour, fill=tint(colour, 0.55))
        words(c, 4.45, y, name, pos="left")
        words(c, x + 0.08, y, text, pos="right")
