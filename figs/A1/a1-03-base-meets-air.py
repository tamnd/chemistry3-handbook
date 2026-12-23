"""A1, Chapter 3, fig:std-base-meets-air. One carbon dioxide molecule takes two hydroxide ions, and the carbonate takes two protons at two pH values."""

from _a1_03 import BASE, INDICATOR, SALT, STRUT, page, tint

from chb.figlib import FULL, figure, particles


@figure("a1-03-base-meets-air", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Above: a molecule of carbon dioxide and two hydroxide ions become one carbonate ion and one water molecule. Below: a scale of pH from 11 to 3. Near 10 the carbonate takes "
            "its first proton, near 6 the second one. One indicator turns at 8.3, between the two, and another one near 4, after both.")
def meets(c):
    page(c, FULL, 2.3)
    c.polygon([(0.05, 3.1), (13.41, 3.1), (13.41, 5.8), (0.05, 5.8)], fill="#E8F2F7", color=None)
    particles.molecule(c, (1.4, 4.6), "CO2", r=0.27)
    c.text((2.95, 4.6), "$+$")
    particles.molecule(c, (3.9, 4.95), "OH-", r=0.27)
    particles.molecule(c, (3.9, 4.2), "OH-", r=0.27)
    c.arrow((5.4, 4.6), (7.1, 4.6), color="ink", width=1.8)
    particles.molecule(c, (8.6, 4.65), "CO3^2-", r=0.27)
    c.text((10.2, 4.6), "$+$")
    particles.molecule(c, (11.6, 4.65), "H2O", r=0.27)
    for x, t in ((1.4, "from the air"), (4.1, "two hydroxides"), (8.6, "one carbonate"), (11.6, "one water")):
        c.text((x, 3.42), STRUT + t, color="mutedtext")
    at = lambda ph: 0.9 + 11.6 * (11 - ph) / 8
    y = 1.35
    c.arrow((at(11), y), (at(2.75), y), color="ink", width=1.1)
    for p in range(3, 12):
        c.segment((at(p), y - 0.07), (at(p), y + 0.07), color="ink", width=0.8)
        c.text((at(p), y - 0.12), STRUT + str(p), pos="below", color="mutedtext")
    for p, t in ((10.3, "first proton"), (6.3, "second proton")):
        c.polygon([(at(p) - 0.75, y + 0.02), (at(p) + 0.75, y + 0.02), (at(p) + 0.75, y + 0.3), (at(p) - 0.75, y + 0.3)], fill=tint(SALT, 0.6), color=None)
        c.text((at(p), y + 0.32), STRUT + t, pos="above", color=SALT)
    for p, ink, t in ((8.3, INDICATOR, "one indicator"), (4.0, BASE, "another one")):
        c.segment((at(p), y - 0.25), (at(p), y + 0.62), color=ink, width=2.4)
        c.text((at(p), y + 0.65), STRUT + t, pos="above", color=ink)
    c.text((0.05, 0.25), STRUT + "pH of the flask, as acid runs in", pos="right", color="mutedtext")
