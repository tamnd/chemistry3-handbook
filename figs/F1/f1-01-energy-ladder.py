"""F1, Chapter 1, fig:uni-energy-ladder. One energy on four scales, for a photon or for a mole of them."""

from _f1_01 import CHARGE, LIGHT, NA, NUMBER, PLANCK, UNIT, WHOLE

from chb.figlib import FULL, figure

EV = CHARGE * NA / 1000                            # kJ/mol for one electronvolt
WAVES = PLANCK * LIGHT * 100 * NA / 1000           # kJ/mol for one wave per centimetre
LENGTH = PLANCK * LIGHT * NA / 1000 * 1e9          # kJ/mol times nm
assert round(EV, 3) == 96.485 and round(EV / WAVES, 1) == 8065.5 and round(LENGTH / 500) == 239


@figure("f1-01-energy-ladder", size=(FULL, 2.5), kind="graph",
        alt="Four level scales one above the other. Kilojoules per mole from 0 to 500, electronvolts per molecule from 0 to 5, waves per "
            "centimetre from 0 to 40,000, and the wavelength in nanometres, which goes from 1200 on the left to 250 on the right with "
            "uneven steps. An upright line at 239 kilojoules per mole meets 2.48 electronvolts, 20,000 waves per centimetre and 500 "
            "nanometres.")
def energy_ladder(c):
    c.fixed = 1.0
    x0, k = 2.6, 10.2 / 500
    at = LENGTH / 500
    for low, high in ((1.42, 4.75), (0.12, 0.96)):      # the line stops above the words 20,000 and 500
        c.segment((x0 + k * at, low), (x0 + k * at, high), color=WHOLE, width=1.6)
    rows = (("kJ/mol", NUMBER, [(v, str(v)) for v in range(0, 501, 100)]),
            ("eV", NUMBER, [(v * EV, str(v)) for v in range(6)]),
            ("cm$^{-1}$", UNIT, [(v * WAVES, f"{v:,}") for v in range(0, 40001, 10000)]),
            ("nm", UNIT, [(LENGTH / v, str(v)) for v in (1200, 700, 500, 400, 300, 250)]))
    for i, (name, colour, marks) in enumerate(rows):
        y = 4.2 - 1.3 * i
        c.text((0, y), name, pos="right", gap=0, color=colour)
        c.segment((x0, y), (x0 + 10.3, y), color=colour, width=1.2)
        for v, words in marks:
            assert v <= 500
            c.segment((x0 + k * v, y - 0.1), (x0 + k * v, y + 0.1), color=colour, width=1.0)
            c.text((x0 + k * v, y - 0.42), words, pos="center", color=colour)
    c.text((x0 + k * at, 5.05), "green light", pos="center", color=WHOLE)
