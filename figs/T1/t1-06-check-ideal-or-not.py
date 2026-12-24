"""T1, Chapter 6, Section 2, for the check. Six gases, with their temperature and their whole pressure."""

from _t1 import page
from _t1_06 import GREY, rect, tint, words

from chb.figlib import FULL, figure

H = 2.4
GASES = (("A", "nitrogen", "25 °C, 1 bar"), ("B", "carbon dioxide", "20 °C, 1 bar"), ("C", "hydrogen", "25 °C, 20 bar"),
         ("D", "steam", "120 °C, 1 bar"), ("E", "propane", "25 °C, 5 bar"), ("F", "methane", "10 °C, 60 bar"))


@figure("t1-06-check-ideal-or-not", size=(FULL, H), kind="drawing",
        alt="Six pipes. A: nitrogen, 25 degrees Celsius, 1 bar. B: carbon dioxide, 20 degrees, 1 bar. C: hydrogen, 25 degrees, 20 bar. D: steam, 120 degrees, 1 bar. E: propane, 25 degrees, 5 bar. F: methane, 10 degrees, 60 bar.")
def way(c):
    page(c, FULL, H)
    for k, (name, gas, state) in enumerate(GASES):
        x, y = (0.9, 7.6)[k // 3], 4.85 - 1.85 * (k % 3)
        rect(c, x, y - 0.6, x + 5.3, y + 0.6, colour=None, fill=tint(GREY, 0.9))
        for d in (-0.6, 0.6):
            c.segment((x, y + d), (x + 5.3, y + d), width=1.3)
        words(c, x - 0.35, y, name)
        words(c, x + 2.65, y, [gas, state])
