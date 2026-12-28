"""B3, Chapter 5, fig:dmg-photon-bond. The energy of one mole of photons is N_A h c / wavelength."""

from _b3 import EDGE, page, tint
from _b3_05 import words
from chb.figlib import FULL, figure

NAH = 6.02214e23 * 6.62607e-34 * 2.99792e8      # J m for one mole; in kJ/mol times nm it is a million times larger


@figure("b3-05-photon-against-bond", size=(FULL, 1.7), aspect="auto", kind="graph",
        alt="A line of energies from 200 to 500 kilojoules per mole. Coloured marks stand for light of 550, 450, 340, 310 and 260 nanometres. A thick grey mark at 350 stands for a single bond between two carbon atoms. Only the light of 340, 310 and 260 nanometres lies at or right of it.")
def photon_against_bond(c):
    page(c, FULL, 1.7)
    x0, x1 = 0.6, 12.9
    def at(e):
        return x0 + (x1 - x0) * (e - 200) / 300
    border = NAH / 350 * 1e6
    c.polygon([(at(350), 1.35), (x1, 1.35), (x1, 3.0), (at(350), 3.0)], fill=tint("#7C3AED", 0.88), color=None)
    c.segment((x0, 1.35), (x1, 1.35), color=EDGE, width=1.0)
    for e in range(200, 501, 50):
        c.segment((at(e), 1.35), (at(e), 1.22), color=EDGE, width=0.8)
        words(c, at(e), 0.95, str(e))
    words(c, x1, 0.4, "energy in kJ for one mole", "left", "mutedtext")
    for nm, ink in ((550, "#65A30D"), (450, "#2563EB"), (340, "#6D28D9"), (310, "#6D28D9"), (260, "#6D28D9")):
        e = NAH / nm * 1e6
        if (e > 350) != (nm < border):
            raise ValueError(nm)
        c.segment((at(e), 1.35), (at(e), 2.55), color=ink, width=3.0)
        words(c, at(e) + (0.1 if nm == 340 else 0), (2.2 if nm == 340 else 2.8), f"{nm} nm", "right" if nm == 340 else "center", ink)
    c.segment((at(350), 1.35), (at(350), 3.75), color="#334155", width=2.0, dash="dashed")
    words(c, at(350) + 0.15, 3.7, "a C\u2013C bond, 350 kJ/mol", "right")
    words(c, at(350) - 0.15, 3.7, "too weak", "left", "mutedtext")
