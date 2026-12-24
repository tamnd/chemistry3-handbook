"""P7, Chapter 2, fig:sit-junction-sizes. Five borders of 0.1 mol/L, measured and computed (Mesmer and Holmes 1991, Table II)."""

from _p7 import STRUT, page, tint

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

ROWS = (("HCl", "LiCl", 34.9, 36.1), ("HCl", "NaCl", 33.1, 33.4), ("HCl", "KCl", 26.8, 28.5), ("KCl", "LiCl", 8.8, 7.6),
        ("KCl", "NaCl", 6.4, 4.9))                                                          # mV: measured, Henderson
assert max(abs(a - b) for _, _, a, b in ROWS) < 1.8


@figure("p7-02-junction-sizes", size=(FULL, 2.6), kind="graph",
        alt="Five level bars in millivolts with a ring beside the end of each. Hydrochloric acid with lithium chloride 34.9 and 36.1, "
            "with sodium chloride 33.1 and 33.4, with potassium chloride 26.8 and 28.5, potassium chloride with lithium chloride "
            "8.8 and 7.6, with sodium chloride 6.4 and 4.9.")
def sizes(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 40), (0, 5), box=(3.0, 1.15, 12.6, 6.1))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40), yticks=(), over=0.15)
    for k, (one, two, seen, said) in enumerate(ROWS):
        y = 4.5 - k
        c.path([f(0, y - 0.27), f(seen, y - 0.27), f(seen, y + 0.27), f(0, y + 0.27)], closed=True, width=0.7, fill=tint("accent", 0.6))
        c.circle(f(said, y), 0.13, width=1.2, fill="white", layer=MARK)
        c.text(f(0, y), STRUT + f"{one} and {two}", pos="left", gap=3)
        c.text(f(0, y), f"{seen}", pos="right", gap=4)
    c.text((7.8, 0.4), STRUT + "mV between the two waters")
    c.path([f(18, 1.05), f(20.5, 1.05), f(20.5, 1.4), f(18, 1.4)], closed=True, width=0.7, fill=tint("accent", 0.6))
    c.text(f(21, 1.22), STRUT + "measured, with its number", pos="right", gap=0)
    c.circle(f(19.25, 0.5), 0.13, width=1.2, fill="white", layer=MARK)
    c.text(f(21, 0.5), STRUT + "Henderson's formula", pos="right", gap=0)
