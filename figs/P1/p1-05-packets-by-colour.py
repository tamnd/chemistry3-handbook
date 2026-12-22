"""P1, Chapter 5, fig:lin-packets-by-colour. The energy of one photon in eV, and of a mole of them in kJ, for seven
wavelengths, beside the energy that it takes to break the bonds of Cl2 and of O2. Heats of formation of the atoms at
298 K from the NIST Chemistry WebBook: Cl 121.301, O 249.18 kJ/mol."""

from _p1_05 import HC, MOLAR, colour

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

WAVES = (1000, 700, 600, 500, 400, 300, 200)
CL2, O2 = 2 * 121.301, 2 * 249.18
assert round(HC * MOLAR / CL2) == 493 and round(HC * MOLAR / O2) == 240
assert [round(HC / w, 2) for w in WAVES] == [1.24, 1.77, 2.07, 2.48, 3.10, 4.13, 6.20]
assert [round(HC / w * MOLAR) for w in WAVES] == [120, 171, 199, 239, 299, 399, 598]


@figure("p1-05-packets-by-colour", size=(FULL, 3.0), kind="graph",
        alt="Seven bars for photons of 1000, 700, 600, 500, 400, 300 and 200 nanometres, with energies of 1.24, 1.77, 2.07, "
            "2.48, 3.10, 4.13 and 6.20 electronvolts. The scale on the right is in kilojoules per mole. A dashed line at "
            "243 marks the bond of chlorine, reached from 493 nanometres down, and one at 498 marks the bond of oxygen, "
            "reached from 240 nanometres down.")
def packets_by_colour(c):
    k, x0, x1 = 0.78, 1.2, 11.6
    for e in range(7):
        c.segment((x0, k * e), (x1, k * e), color="light", width=0.4)
        c.text((x0, k * e), str(e), pos="left", gap=4, size="footnotesize")
    for m in range(0, 601, 100):
        y = k * m / MOLAR
        c.segment((x1, y), (x1 + 0.1, y), color="ink", width=0.6)
        c.text((x1 + 0.1, y), str(m), pos="right", gap=3, size="footnotesize")
    c.segment((x0, 0), (x0, k * 6.5), color="ink", width=0.7)
    c.segment((x1, 0), (x1, k * 6.5), color="ink", width=0.7)
    c.segment((x0, 0), (x1, 0), color="ink", width=0.7)
    c.text((x0 - 0.5, k * 6.5), "eV for one", pos="above", gap=4, size="footnotesize")
    c.text((x1 + 0.4, k * 6.5), "kJ for a mole", pos="above", gap=4, size="footnotesize")
    for i, w in enumerate(WAVES):
        x, y = x0 + 0.9 + 1.45 * i, k * HC / w
        fill = "#7F1D1D" if w > 750 else colour(w if w > 400 else 405) if w >= 400 else "#6B7280"
        c.polygon([(x - 0.42, 0), (x + 0.42, 0), (x + 0.42, y), (x - 0.42, y)], color="ink", width=0.5, fill=fill)
        c.text((x, 0.32), f"{HC / w:.2f}", pos="center", size="footnotesize", color="ink" if w in (500, 600) else "white")
        c.text((x, 0), str(w), pos="below", gap=4, size="footnotesize")
    c.text(((x0 + x1) / 2, -0.4), "wavelength in nm", pos="below", gap=4)
    for e, words in ((CL2, "breaks Cl₂"), (O2, "breaks O₂")):
        y = k * e / MOLAR
        c.segment((x0, y), (x1, y), color="ink", width=0.9, dash="dashed")
        c.text((x0 + 0.1, y), words, pos="above right", gap=2)
