"""P1, Chapter 8, fig:pul-ion-against-atom. Na against its ion, Cl against its ion, like against like."""

from _p1_08 import CLOUD, ION, METAL, RADIUS

from chb.figlib import FULL, figure, tint

LOOSE = 175                            # pm, van der Waals radius of chlorine, element page of PubChem


@figure("p1-08-ion-against-atom", size=(FULL, 2.3), kind="particles",
        alt="Four discs to one scale. A sodium atom in the metal has the radius 186 picometres, and the sodium ion has 99. A "
            "chlorine atom beside a neighbour has 175, and the chloride ion has 180, nearly the same. A dashed ring in the "
            "chlorine atom shows its smaller covalent radius, 102.")
def ions(c):
    k = 1 / 125
    for x, r, name, words in ((0, METAL["Na"], r"\mathrm{Na}", "in the metal"), (3.35, ION["Na"], r"\mathrm{Na}^{+}", "in a crystal"),
                              (7.6, LOOSE, r"\mathrm{Cl}", "beside a neighbour"), (11.7, ION["Cl"], r"\mathrm{Cl}^{-}", "in a crystal")):
        c.circle((x, 0), r * k, fill=tint(CLOUD, 0.6), color="ink", width=0.7)
        c.label((x, 0.22), name, pos="center")
        c.label((x, -0.28), f"{r:.0f}", pos="center")
        c.text((x, -1.95), words)
    c.circle((7.6, 0), RADIUS["Cl"] * k, color="muted", width=0.7, dash="dashed")
    c.arrow((1.75, 0), (2.4, 0), width=1.2)
    c.arrow((9.3, 0), (9.95, 0), width=1.2)
