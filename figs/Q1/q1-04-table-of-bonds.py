"""Q1, Chapter 4, fig:vib-table-of-bonds. Nine molecules of two atoms: first step, force constant, zero-point energy, and spread, computed from data/Q1/diatomic-constants."""

from _q1_04 import FULL, GREY, INK, KINETIC, POTENTIAL, SQUARE, TOTAL, atom, box, first, page, rest, spread, stiff, text

from chb.figlib import figure

COLOURS = "real"
H = 3.5
KINDS = (("H2", "H_2", "H", "H"), ("D2", "D_2", "D", "D"), ("HCl", "HCl", "H", "Cl"), ("DCl", "DCl", "D", "Cl"), ("CO", "CO", "C", "O"), ("N2", "N_2", "N", "N"), ("O2", "O_2", "O", "O"),
         ("F2", "F_2", "F", "F"), ("I2", "I_2", "I", "I"))
SIZE = {"H": 0.13, "D": 0.13, "Cl": 0.22, "I": 0.25}
COLS = (("first step", "(cm⁻¹)", first, 0, TOTAL), ("force constant", "(N/m)", stiff, 0, POTENTIAL), ("lowest energy", "(kJ/mol)", rest, 2, KINETIC), ("spread", "(pm)", spread, 2, SQUARE))
assert [round(stiff(k[0])) for k in KINDS] == [575, 576, 516, 516, 1902, 2295, 1177, 470, 172]
assert [round(spread(k[0]), 2) for k in KINDS] == [8.72, 7.33, 7.59, 6.42, 3.37, 3.20, 3.65, 4.40, 3.52]


@figure("q1-04-table-of-bonds", size=(FULL, H), kind="drawing",
        alt="A table with nine rows and four columns of numbers with bars. First step in cm⁻¹, force constant in N/m, lowest energy in kJ/mol, spread in pm. "
            + " ".join(f"{k[0]}: {first(k[0]):.0f}, {stiff(k[0]):.0f}, {rest(k[0]):.2f}, {spread(k[0]):.2f}." for k in KINDS))
def table(c):
    page(c, FULL, H)
    top, row = 7.55, 0.76
    xs = [3.0 + 2.62 * i for i in range(4)]
    for (a, b, get, dig, col), x in zip(COLS, xs):
        text(c, x, top + 0.95, a, INK, "right", gap=0)
        text(c, x, top + 0.52, b, INK, "right", gap=0)
        most = max(get(k[0]) for k in KINDS)
        for i, k in enumerate(KINDS):
            y = top - row * (i + 0.5)
            text(c, x, y + 0.08, f"{get(k[0]):.{dig}f}" if get(k[0]) < 10000 else "", INK, "right", gap=0)
            box(c, x, y - 0.27, x + 2.25 * get(k[0]) / most, y - 0.17, col, 0.25)
    c.segment((0.2, top + 0.2), (13.3, top + 0.2), color=INK, width=0.9)
    for i, (_, name, p, q) in enumerate(KINDS):
        y = top - row * (i + 0.5)
        a, b = SIZE.get(p, 0.17), SIZE.get(q, 0.17)
        c.segment((0.6, y), (1.15, y), color=INK, width=1.6)
        atom(c, 0.6, y, a, p)
        atom(c, 1.15, y, b, q)
        text(c, 1.7, y, f"$\\mathrm{{{name}}}$", INK, "right", gap=0)
        if i:
            c.segment((0.2, y + row / 2), (13.3, y + row / 2), color=GREY, width=0.25)
