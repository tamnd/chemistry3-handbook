"""S13, Chapter 7, fig:roo-four-s-under-three-d. The last electron of sodium and of potassium: 3s, and 4s against 3d. The energies
are from the levels of NIST."""

from _s13 import page
from _s13_07 import SUB

from chb.figlib import FULL, figure
from chb.figlib.levels import Axis

SODIUM, POTASSIUM, UP = 5.139, 4.341, 2.670        # eV: the two first prices, and how far 3d lies over 4s in potassium


@figure("s13-07-four-s-under-three-d", size=(FULL, 2.6), kind="energy-profile",
        alt="An axis of energy in eV, where 0 is an electron far away. Sodium: the last electron stands on the level 3s at minus 5.14. Potassium: the "
            "last electron stands on the level 4s at minus 4.34, and the level 3d is empty at minus 1.67. Arrows up to 0 show the prices 5.14, 4.34 "
            "and 1.67 eV.")
def last(c):
    page(c, FULL, 2.6)
    a = Axis(c, -6, 0, height=5.3, step=1, at=(1.35, 0.55), name="E")
    a.next = 2.6
    na = a.column({r"3\mathrm{s}": -SODIUM}, width=2.5, title="", gap=1.0)
    ka = a.column({r"4\mathrm{s}": -POTASSIUM, r"3\mathrm{d}": UP - POTASSIUM}, width=3.6)
    c.segment((1.35, a.y(0)), (12.9, a.y(0)), color="muted", width=0.8, dash="dashed")
    c.text((12.9, a.y(0) + 0.08), "electron far away", pos="above left", size="footnotesize", color="mutedtext")
    for col, level, word, x in ((na, r"3\mathrm{s}", f"{SODIUM:.2f}", 0.3), (ka, r"4\mathrm{s}", f"{POTASSIUM:.2f}", 0.25), (ka, r"3\mathrm{d}", f"{POTASSIUM - UP:.2f}", 0.75)):
        colour = SUB["d"] if "d}" in level else SUB["s"]
        dash = "dashed" if "d}" in level else "solid"
        col.jump(level, 0, rf"{word}\ \mathrm{{eV}}", x=x, color=colour, dash=dash)
        if dash == "solid":
            col.electrons(level, "u", x=x + 0.35 if col is na else 0.55)
    y = a.y(-6) - 0.05
    c.text(((na.x0 + na.x1) / 2, y), "sodium, electron 11", pos="center")
    c.text(((ka.x0 + ka.x1) / 2, y), "potassium, electron 19", pos="center")
