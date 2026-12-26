"""P7, Chapter 4, fig:lay-four-salts-one-dip. Four salts with 0.3 mmol/L, from data/P7/platinum-dip."""

from _p7 import STRUT, page
from _p7_04 import capacitance, names

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

SALTS = (("Li", "lithium", "solid", 0.505), ("Na", "sodium", "dashed", 0.525), ("K", "potassium", "dotted", 0.53), ("Cs", "caesium", "dash dot", 0.56))


@figure("p7-04-four-salts-one-dip", size=(FULL, 3.0), kind="graph",
        alt="The capacitance from 0.42 to 0.62 volts for four salts. The lowest places are marked by dots: lithium at 0.505 volts, sodium at 0.525, potassium at 0.53 "
            "and caesium at 0.56. The curve of caesium lies higher than the other three.")
def four(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0.42, 0.62), (60, 160), box=(1.5, 1.25, 11.0, 6.4))
    f.axes("", "", "", "", xticks=(0.45, 0.5, 0.55, 0.6), yticks=(60, 80, 100, 120, 140, 160), over=0.15)
    names(c, f, "volts against hydrogen in the same acid", "measured, µF/cm²")
    for k, (salt, words, dash, low) in enumerate(SALTS):
        pts = [(e, v) for e, v in capacitance("four-salts", salt) if 0.4199 < e < 0.6201 and v <= 160]
        v, e = min((v, e) for e, v in pts if 0.45 < e < 0.62)
        assert abs(e - low) < 1e-9
        ink = "accent" if salt in ("Li", "Cs") else "ink"
        f.curve(([p for p, _ in pts], [q for _, q in pts]), dash=dash, width=1.7 if ink == "accent" else 1.2, color=ink)
        c.circle(f(e, v), 0.09, color=ink, width=0.6, fill=ink, layer=MARK)
        at = ((0.488, 74), (0.512, 67), (0.55, 74), (0.531, 125))[k]
        c.text(f(*at), STRUT + words, color=ink, pos="right" if k > 1 else "", gap=0) if k > 1 else c.text(f(*at), STRUT + words, color=ink)
