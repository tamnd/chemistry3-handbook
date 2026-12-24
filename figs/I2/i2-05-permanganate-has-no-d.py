"""I2, Chapter 5, fig:hue-no-d. Six ions: d electrons, colour and strength."""

from _i2_05 import page
from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = ((r"$\mathrm{[Ti(H_2O)_6]^{3+}}$", "Ti(III)", "1", "violet, pale", "inside the d shelves"),
        (r"$\mathrm{[Mn(H_2O)_6]^{2+}}$", "Mn(II)", "5", "nearly none", "inside, a spin must turn"),
        (r"$\mathrm{[Zn(H_2O)_6]^{2+}}$", "Zn(II)", "10", "none", "no free place"),
        (r"$\mathrm{[Al(H_2O)_6]^{3+}}$", "Al(III)", "0", "none", "no electron to lift"),
        (r"$\mathrm{[CrO_4]^{2-}}$", "Cr(VI)", "0", "yellow, strong", "from oxygen to the metal"),
        (r"$\mathrm{[MnO_4]^-}$", "Mn(VII)", "0", "violet, strong", "from oxygen to the metal"))


@figure("i2-05-permanganate-has-no-d", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table with six ions. Titanium(III) with water: one d electron, pale violet, a jump inside the d shelves. Manganese(II) with water: five, nearly no colour, a spin must turn. Zinc(II) with "
            "water: ten, no colour, no free place. Aluminium(III) with water: none, no colour, no electron to lift. Chromate: no d electron, strong yellow, an electron comes from "
            "oxygen. Permanganate: no d electron, strong violet, an electron comes from oxygen.")
def permanganate_has_no_d(c):
    page(c, FULL, 2.55)
    head = [r"\strut " + w for w in ("ion", "metal", "d electrons", "colour", "what the electron does")]
    Table(c, [[r"\strut " + w for w in row] for row in ROWS], head=head, height=0.84, widths=[2.6, 1.7, 2.0, 2.6, 4.3], at=(0.1, 6.2),
          align=["center", "center", "center", "left", "left"])
