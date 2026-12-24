"""I2, Chapter 5, fig:hue-sheet-titanium. The sheet of the milestone: the band and three empty lines, no answer."""

from _i2_05 import AIMS, Strip, band, page, tint
from _i2_numbers import GAP
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-sheet-titanium", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="A sheet to fill in. Left: the model band of titanium(III) with six water above a rainbow from 400 to 700 nm, with thin lines at each 20 nm and no number at the top. Right: five empty lines: top in nm, "
            "gap per centimetre, gap in kJ per mole, colour that is taken, colour that is left.")
def sheet_titanium(c):
    page(c, FULL, 3.0)
    s = Strip(c, 0.5, 8.0)
    for nm in range(400, 701, 20):
        c.segment((s.x(nm), 1.9), (s.x(nm), 6.9), color="light", width=1.0 if nm % 100 == 0 else 0.5)
    s.curve(1.9, 6.6, band(GAP["[Ti(H2O)6]3+"][0]), 1.05, color=AIMS, fill=None)
    c.segment((0.5, 1.9), (8.1, 1.9), width=1.0)
    s.rainbow(1.3, 1.8)
    s.ticks(1.25)
    c.text((4.2, 0.35), r"\strut $\mathrm{[Ti(H_2O)_6]^{3+}}$, one electron", gap=0, color="muted")
    for k, words in enumerate(("top of the band", "gap", "gap", "it takes", "you see")):
        y = 6.4 - 1.2 * k
        c.text((8.7, y), r"\strut " + words, pos="right", gap=0)
        c.segment((8.7, y - 0.6), (11.9, y - 0.6), color="muted", width=0.9)
        c.text((12.0, y - 0.5), r"\strut " + ("nm", r"cm$^{-1}$", "kJ/mol", "", "")[k], pos="right", gap=0, color="muted")
    assert tint(AIMS, 0.5)
