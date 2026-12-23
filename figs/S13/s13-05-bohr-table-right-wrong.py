"""S13, Chapter 5, fig:fla-bohr-table-right-wrong. What Bohr's atom of 1913 says, set against what was measured. The numbers for the
way out of the atom are those of P1, Chapter 5: 13.6 eV for hydrogen, and for helium 28.9 eV from the rings and 24.6 eV measured."""

from _s13 import page

from chb.figlib import FILL, FULL, figure, tint

GOOD, BAD = "#15803D", "#B91C1C"
ROWS = (("the electron has only some energies", "each line fits a drop", True),
        ("hydrogen: 13.6 eV to get out", "13.6 eV", True),
        ("helium: 28.9 eV to get one out", "24.6 eV", False),
        ("the electron runs on a ring", "no measurement shows a track", False))


@figure("s13-05-bohr-table-right-wrong", size=(FULL, 1.95), kind="drawing",
        alt="A table with four rows. Bohr's atom says that the electron has only some energies: every line fits, right. It says 13.6 electronvolts for hydrogen: measured 13.6, right. "
            "It says 28.9 electronvolts for helium: measured 24.6, wrong. It says that the electron runs on a ring: no measurement shows a track, wrong.")
def table(c):
    page(c, FULL, 1.95)
    h, top = 1.0, 4.15
    for x, words in ((0.25, "Bohr's atom says"), (7.0, "the measurement says")):
        c.text((x, 4.55), rf"\strut \textbf{{{words}}}", pos="right", gap=0)
    for k, (says, found, good) in enumerate(ROWS):
        y = top - h * (k + 1)
        ink = GOOD if good else BAD
        c.path([(0.1, y + 0.06), (12.95, y + 0.06), (12.95, y + h - 0.06), (0.1, y + h - 0.06)], closed=True, color=None, fill=tint(ink, 0.88), layer=FILL)
        m = y + h / 2
        c.text((0.25, m), r"\strut " + says, pos="right", gap=0)
        c.text((7.0, m), r"\strut " + found, pos="right", gap=0)
        if good:
            c.path([(12.15, m), (12.35, m - 0.22), (12.72, m + 0.26)], color=ink, width=2.4)
        else:
            c.segment((12.2, m - 0.22), (12.66, m + 0.22), color=ink, width=2.4)
            c.segment((12.2, m + 0.22), (12.66, m - 0.22), color=ink, width=2.4)
