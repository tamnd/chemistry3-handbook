"""I2, Chapter 1, fig:wer-needle. The value of the salt with three ammonia and three nitrite, with the bands of its neighbours in 500 litres."""

from _i2_01 import COBALT, f, needle_axis, page, value

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-01-needle-of-the-third-salt", size=(FULL, 1.5), aspect="auto", kind="graph",
        alt="The axis of the molar conductivity from 0 to 300 for 500 litres. A grey band for salts with two ions goes from 97 to 103.5, one for "
            "salts with three ions from 224.6 to 244.7. The measured salt stands at 7.43, close to zero and far from both bands.")
def needle_of_the_third_salt(c):
    page(c, FULL, 1.5)
    at = needle_axis(c, 0.7, 12.9, 1.2, hi=300, step=50)
    two = sorted((value("Erdmannsches Salz", 500), value("Karbonatotetraminkobaltbromid", 500)))
    three = sorted((value("Xanthokobaltbromid", 500), value("Bromopurpureokobaltbromid", 500)))
    for (a, b), words in ((two, "two ions"), (three, "three ions")):
        c.polygon([(at(a), 1.21), (at(b), 1.21), (at(b), 2.9), (at(a), 2.9)], fill="#CBD5E1", color=None, width=0)
        c.text(((at(a) + at(b)) / 2, 3.2), rf"\strut {words}", gap=0, color="muted")
    v = value("Hexaminkobaltnitrit", 500)
    c.arrow((at(v), 2.5), (at(v), 1.25), color=COBALT, width=2.0)
    c.text((at(v) - 0.05, 2.85), f("[Co(NO2)3(NH3)3]") + rf": \textbf{{{v:.2f}}}", pos="right", gap=0, color=COBALT)
