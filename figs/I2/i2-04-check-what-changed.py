"""I2, Chapter 4, fig:cfs-check-changed. Two tubes with nickel and four lines to answer with the same or not the same."""

from _i2_04 import formula, page
from _i2_complex import octahedron

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-04-check-what-changed", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Left a nickel with six water and a blue-green patch, in the middle a nickel with six ammonia and a deep blue patch. Right four lines with an "
            "empty box each: the metal, its charge, the number of d electrons, the neighbours.")
def check_what_changed(c):
    page(c, FULL, 2.2)
    for x, kind, hue, words in ((2.1, "H2O", "#5CC4A0", r"[Ni(H_2O)_6]^{2+}"), (6.0, "NH3", "#1E40AF", r"[Ni(NH_3)_6]^{2+}")):
        octahedron(c, x, 3.35, "Ni", [kind] * 6, s=1.2)
        c.rounded_rect(x - 1.5, 0.35, x - 0.95, 0.9, 0.08, fill=hue, color="ink", width=0.8)
        c.label((x - 0.75, 0.62), formula(words), pos="right", gap=0)
    c.text((8.6, 5.0), "the same in both?", pos="right", gap=0, color="muted")
    for k, line in enumerate(("the metal", "its charge", "the number of d electrons", "the neighbours")):
        y = 4.15 - 0.85 * k
        c.rounded_rect(8.6, y - 0.24, 9.08, y + 0.24, 0.05, width=1.0, fill="white")
        c.text((9.35, y), r"\strut " + line, pos="right", gap=0)
