"""Q2, Chapter 3, fig:bas-energy-settled. The energy and the polarizability of water in three sets, in percent of the value in aug-cc-pVQZ or cc-pV5Z. Data: data/Q2/water-ladder and set-trials."""
from _q2_03 import FULL, HF, INK, SET, STRUT, WIDE, bar, figure, ladder, num, page, table


@figure("q2-03-error-energy-settled", size=(FULL, 2.3), kind="graph",
        alt="Six bars. The three upper ones, for the energy in cc-pVDZ, cc-pVTZ and cc-pVQZ, all reach the line at 100 percent. The three lower ones, for the polarizability in the same sets, end before the line, the first of them far before it.")
def settled(c):
    page(c, FULL, 2.3)
    energy = {k: v[1] for k, v in ladder().items()}
    pull = {r["set"]: float(r["polarizability_A3"]) for r in table("set-trials", "pulled")}
    x0, k = 5.0, 0.068
    c.segment((x0 + 100 * k, 0.75), (x0 + 100 * k, 5.6), color=INK, width=1.0, dash="dashed")
    for j, (words, values, end, digits, colour) in enumerate((("energy", energy, energy["cc-pv5z"], 3, HF), ("polarizability", pull, pull["aug-cc-pvqz"], 0, WIDE))):
        c.text((0.1, 4.3 - 2.5 * j), STRUT + words, pos="right", gap=0, color=colour)
        for i, s in enumerate(("cc-pvdz", "cc-pvtz", "cc-pvqz")):
            y, v = 4.85 - 0.72 * i - 2.5 * j, 100 * values[s] / end
            c.text((x0 - 0.15, y + 0.25), STRUT + SET[s], pos="left", gap=0)
            bar(c, x0, y, x0 + k * v, y + 0.5, colour)
            c.text((x0 + 100 * k + 0.2, y + 0.25), STRUT + num(v, digits) + r" \%", pos="right", gap=0, color=colour)
    c.text((x0 + 50 * k, 0.3), STRUT + "share of the value at the end of the ladder", color="muted")
