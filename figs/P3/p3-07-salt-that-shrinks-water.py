"""P3, Chapter 7, fig:pot-salt-that-shrinks-water. The room of one mole of three salts in much water."""

from _p3_07 import SALT, minus, tint

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph

COLOURS = "real"
BARS = (("KCl", 27.2, "potassium chloride"), ("NaCl", 16.4, "table salt"), ("MgSO$_4$", -4.74, "magnesium sulfate"))


@figure("p3-07-salt-that-shrinks-water", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="Three bars of a volume in cubic centimetres per mole. Potassium chloride goes up to 27.2 and table salt to 16.4. "
            "Magnesium sulfate goes down to minus 4.7.")
def bars(c):
    ph.plot_frame(c, 0, 3, -10, 30, x="", y=r"V_\mathrm{B}", yunit="cm³/mol", xticks=[], yticks=[-10, 0, 10, 20, 30])
    for k, (salt, v, name) in enumerate(BARS):
        x, colour = k + 0.5, SALT if v > 0 else "#B45309"
        c.path([(x - 0.26, 0), (x + 0.26, 0), (x + 0.26, v), (x - 0.26, v)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.6),
               layer=BACK)
        c.text((x, max(v, 0)), minus(v, 1), pos="above", gap=3)
        c.text((x, -7.6 if v < 0 else -2.4), name, size="footnotesize")
    c.segment((0, 0), (3, 0), width=0.9)
