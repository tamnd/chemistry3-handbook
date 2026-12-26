"""I2, Chapter 10, fig:stb-many. log K1 of six metals with seven ligands at 25 °C and ionic strength 0 (minteq.v4.dat). No line is drawn over
the missing iron with glutamate."""
from _i2 import page
from _i2_10 import ROWS, SIX, Frame

from chb.figlib import FULL, figure

H = 3.4
SET = (("NTA", "#7C3AED", "solid", 11.95), ("salicylate", "#BE123C", "solid", 8.05), ("citrate", "#A16207", "solid", 7.0), ("glutamate", "#0E7490", "dashed", 6.05),
       ("glycine", "#1D4ED8", "solid", 5.1), ("sulfate", "#475569", "dashed", 2.6), ("acetate", "#15803D", "solid", 1.5))


@figure("i2-10-row-with-many-ligands", size=(FULL, H), aspect="auto", kind="graph",
        alt="Seven curves over the six metals. NTA, salicylate, citrate, glutamate and glycine climb to copper and fall to zinc. Sulfate and "
            "acetate stay between 1.4 and 2.4. The curve of glutamate has a gap at iron.")
def many(c):
    page(c, FULL, H)
    f = Frame(c, 1.4, 0.75, 10.9, 7.75, (0.7, 6.2), (0, 15))
    f.axes(range(1, 7), [0, 5, 10, 15], xl=[rf"\mathrm{{{m}^{{2+}}}}" for m in SIX])
    c.label((1.4, 8.15), r"\log K_1", pos="right", gap=0)
    for name, hue, dash, y in SET:
        v = ROWS[name]
        have = [a for a in v if a is not None]
        assert max(have) == v[4] or name == "sulfate"
        for k in range(5):
            if v[k] is not None and v[k + 1] is not None:
                c.segment(f.at(k + 1, v[k]), f.at(k + 2, v[k + 1]), color=hue, width=1.6, dash=dash)
        for k, a in enumerate(v):
            if a is not None:
                c.circle(f.at(k + 1, a), 0.085, fill=hue, color="white", width=0.7)
        c.text((10.85, f.y(y)), name, pos="right", gap=0, color=hue)
