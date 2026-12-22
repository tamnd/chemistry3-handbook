"""P2, Chapter 11, fig:ele-ph-meter. A glass electrode in section, and its voltage against the pH."""

from _p2_11 import glass, liquid
from _p2_11_nernst import STEP

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as pl


@figure("p2-11-ph-meter", size=(FULL, 3.1), kind="apparatus",
        alt="Left: a section through a pH meter. A glass tube with a thin round bulb at its end stands in a sample; a wire of "
            "silver goes into the solution of pH 7 inside it. A second wire stands in a salt solution that "
            "touches the sample. A voltmeter joins the two wires. Right: the computed voltage against the pH, a line that falls "
            "by 59 millivolts for each unit and is zero at pH 7.")
def ph_meter(c):
    # the sample
    liquid(c, 0, 0, 5.6, 2.2, "muted", 0.9)
    glass(c, 0, 0, 5.6, 2.8)
    # the bulb: a tube that ends in a thin sphere
    x, r = 1.6, 0.62
    c.circle((x, 0.95), r, width=0.7, fill=tint("#B8860B", 0.8))
    c.path([(x - 0.3, 1.45), (x - 0.3, 4.2), (x + 0.3, 4.2), (x + 0.3, 1.45)], closed=True, color=None, fill="white", layer=BACK)
    c.path([(x - 0.3, 1.42), (x + 0.3, 1.42), (x + 0.3, 3.0), (x - 0.3, 3.0)], closed=True, color=None, fill=tint("#B8860B", 0.8))
    c.segment((x - 0.3, 1.49), (x - 0.3, 4.2), width=1.6)
    c.segment((x + 0.3, 1.49), (x + 0.3, 4.2), width=1.6)
    c.segment((x, 0.95), (x, 5.0), width=1.3, color="#7A7F87")
    # the second electrode: a tube with a salt solution and a small opening
    y = 4.0
    c.path([(y - 0.3, 0.6), (y + 0.3, 0.6), (y + 0.3, 3.0), (y - 0.3, 3.0)], closed=True, color=None, fill=tint("muted", 0.65))
    c.path([(y - 0.08, 0.6), (y - 0.3, 0.6), (y - 0.3, 4.2)], width=1.6)
    c.path([(y + 0.08, 0.6), (y + 0.3, 0.6), (y + 0.3, 4.2)], width=1.6)
    c.segment((y, 1.3), (y, 5.0), width=1.3, color="#7A7F87")
    m = (x + y) / 2
    c.segment((x, 5.0), (m - 0.6, 5.0), width=0.9)
    c.segment((m + 0.6, 5.0), (y, 5.0), width=0.9)
    c.rounded_rect(m - 0.6, 4.65, m + 0.6, 5.35, 0.1, width=0.9, fill="white")
    c.text((m, 5.0), "mV")
    for py, words, tx in ((0.95, "thin glass", x - r), (2.4, "solution with pH 7", x - 0.3), (3.6, "silver wire", x)):
        c.segment((-0.45, py), (tx, py), color="muted", width=0.5)
        c.text((-0.55, py), words, pos="left", gap=0)
    c.segment((y + 0.3, 2.45), (6.0, 2.45), color="muted", width=0.5)
    c.text((6.1, 2.45), "salt water", pos="right", gap=0)
    c.text((6.1, 1.85), "as a bridge", pos="right", gap=0)
    c.text((2.8, -0.4), "the sample")
    f = pl.Frame(c, (0, 14), (-0.45, 0.45), box=(10.3, 0, 15.6, 4.7))
    f.axes(r"\mathrm{pH}", "E", "", "V", xticks=(0, 7, 14), yticks=(-0.4, -0.2, 0, 0.2, 0.4))
    f.curve(lambda p: STEP * (7 - p), 0, 14, color="ink", width=1.8)
    c.text(f(7.4, 0.24), "59 mV for", pos="right", gap=0)
    c.text(f(7.4, 0.14), "one unit", pos="right", gap=0)
