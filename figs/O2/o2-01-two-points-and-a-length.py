"""O2, Chapter 1, fig:mov-two-points. The dipole moment of a whole charge, and the measured one."""

from _o2 import page
from _o2_01 import say
from _o2_numbers import METHANAL

from chb.figlib import FULL, figure

H = 1.75
MU, D = METHANAL["dipole_D"], METHANAL["length_A"]
WHOLE = 4.80 * D
CM = 0.95           # centimetres for one debye


@figure("o2-01-two-points-and-a-length", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. In each row a plus point and a minus point are 1.205 angstroms apart, and beside them stands an arrow for the dipole moment. "
            "Above, the points have one whole charge and the arrow is 5.78 debye long. Below, the points have 0.40 of a charge and the arrow is 2.33 debye long, the measured value.")
def points(c):
    page(c, FULL, H)
    for y, q, mu, words in ((3.35, 1.0, WHOLE, "a whole charge"), (1.35, MU / WHOLE, MU, "the measured dipole")):
        a, b = 1.0, 1.0 + 1.5 * D
        c.segment((a, y), (b, y), color="ink", width=0.8)
        r = 0.16 + 0.2 * q
        for x, ink, sign in ((a, "#1D4ED8", "+"), (b, "#BE123C", "-")):
            c.circle((x, y), r, color=ink, width=1.0, fill="white")
            c.label((x, y), f"\\scriptstyle{sign}", pos="center", color=ink)
        c.label((a, y - 0.42), f"+{q:.2f}\\,e" if q < 1 else "+1\\,e", pos="below", color="#1D4ED8", gap=1)
        c.label((b, y - 0.42), f"-{q:.2f}\\,e" if q < 1 else "-1\\,e", pos="below", color="#BE123C", gap=1)
        say(c, (a + b) / 2, y + 0.62, f"{D:.3f} Å", "mutedtext")
        c.arrow((4.7, y), (4.7 + CM * mu, y), color="ink", width=2.0)
        c.segment((4.95, y - 0.15), (4.95, y + 0.15), color="ink", width=2.0)
        say(c, 4.7, y + 0.55, words, pos="right")
        say(c, 4.7 + CM * mu + 0.2, y, r"\textbf{" + f"{mu:.2f} D" + "}", pos="right")
