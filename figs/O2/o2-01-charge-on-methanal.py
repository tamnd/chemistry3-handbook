"""O2, Chapter 1, fig:mov-charge. The skeleton of methanal, and its charge map from two charges of 0.40."""

from _o2 import CENTRE, page
from _o2_01 import S3, box, ink, say
from _o2_charge import chargemap, strip
from _o2_numbers import METHANAL

from chb.figlib import FULL, figure, molecules

H = 2.0
Q = METHANAL["dipole_D"] / (4.80 * METHANAL["length_A"])


@figure("o2-01-charge-on-methanal", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: methanal with two H atoms, C and O, with a small plus at carbon and a small minus at oxygen. Right: the same molecule with a skin in colours. "
            "The end of oxygen is red with a minus, the side of carbon and of the two H atoms is blue with a plus. Below is the scale from rich to poor.")
def charge(c):
    page(c, FULL, H)
    x, y, b = 3.0, 2.75, 1.15
    for s in (-0.06, 0.06):
        c.segment((x + 0.24, y + s), (x + b * 1.15 - 0.22, y + s), color="ink", width=1.0)
    for s in (1, -1):
        c.segment((x - 0.14, y + 0.24 * s), (x - b / 2 + 0.12, y + s * (S3 * b - 0.2)), color="ink", width=1.0)
        c.label((x - b / 2, y + s * S3 * b), "\\mathrm{H}", pos="center")
    c.label((x, y), "\\mathrm{C}", pos="center")
    c.label((x + 1.15 * b, y), "\\mathrm{O}", pos="center", color=ink("O"))
    c.label((x + 0.12, y + 0.42), "+0.40\\,e", pos="right", color="#1D4ED8", gap=0)
    c.label((x + 1.15 * b + 0.25, y), "-0.40\\,e", pos="right", color="#BE123C", gap=0)
    say(c, 3.4, 0.45, "two charges on the line of C=O", "mutedtext")
    chargemap(c, molecules.structure("structures/formaldehyde.yaml"), {1: Q, 2: -Q}, at=(9.7, 3.0), scale=0.78, signs=((2, "-"), (1, "+")))
    strip(c, 8.1, 0.3, 3.2)
