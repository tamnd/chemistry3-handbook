"""P3, Chapter 6, fig:gib-ruler-for-entropy. The volume of water at two pressures, and the entropy that it loses: from the slopes and from the table."""

from _p3_06 import ENTROPY, STOCK, WORK, dot, page, ph, say, table

from chb.figlib import FULL, figure

H = 2.9
LOW, HIGH = (table(f"water-squeezed/extract/water-{p}bar.csv") for p in (1, 100))
T = LOW["t_C"][:60]
SLOPE = lambda d, i: (d["V_cm3_mol"][i + 1] - d["V_cm3_mol"][i - 1]) / (d["t_C"][i + 1] - d["t_C"][i - 1])
RULER = [-(SLOPE(LOW, i) + SLOPE(HIGH, i)) / 2 * 99 * 0.1 for i in range(1, 60)]           # J/K, at 2 to 60 °C
TABLE = [HIGH["S_J_molK"][i] - LOW["S_J_molK"][i] for i in range(60)]
assert LOW["t_C"] == HIGH["t_C"] and T[0] == 1 and T[59] == 60
assert max(abs(a - b) for a, b in zip(RULER, TABLE[1:], strict=True)) < 4e-4 and round(TABLE[24], 4) == -0.0469


@figure("p3-06-ruler-for-entropy", size=(FULL, H), kind="graph",
        alt="(a) The volume of one mole of water against the temperature at 1 and at 100 bar, from 0 to 60 degrees Celsius. Both curves start flat and get steeper, and the one for 100 bar lies lower. (b) The change of the "
            "entropy from 1 to 100 bar: a line that begins just above zero and falls to minus 0.094 joules per kelvin at 60 degrees, with the dots of the table on it.")
def two_ways(c):
    page(c, FULL, H)
    a = ph.Frame(c, (0, 60), (17.9, 18.35), box=(1.25, 0.85, 5.6, 6.3))
    a.axes("t", "V", r"^\circ\mathrm{C}", r"\mathrm{cm^3}", xticks=(0, 20, 40, 60), yticks=(17.9, 18.0, 18.1, 18.2, 18.3), yticklabels=("17.9", "18.0", "18.1", "18.2", "18.3"), over=0.25, grid=False)
    for d, col, words, t in ((LOW, STOCK, "1 bar", 41), (HIGH, WORK, "100 bar", 44)):
        a.curve((T, d["V_cm3_mol"][:60]), color=col)
        say(c, *a(t, d["V_cm3_mol"][t - 1]), words, col, "above left" if d is LOW else "below right", gap=3)
    b = ph.Frame(c, (0, 60), (-0.1, 0.01), box=(8.35, 0.85, 12.45, 6.3))
    b.axes("t", r"\Delta S", r"^\circ\mathrm{C}", r"\mathrm{J/K}", xticks=(20, 40, 60), yticks=(-0.1, -0.05, 0), yticklabels=("-0.10", "-0.05", "0"), over=0.25, grid=False, xat=0)
    b.curve((T[1:], RULER), color=ENTROPY)
    for t in (2, 10, 20, 30, 40, 50, 60):
        dot(c, b(t, TABLE[t - 1]), "ink", 0.09, True)
    say(c, *b(4, -0.062), "line: slopes", ENTROPY, "right", gap=0)
    say(c, *b(4, -0.071), "dots: table", "ink", "right", gap=0)
    say(c, 0.0, 6.95, "(a)", pos="right", gap=0)
    say(c, 6.9, 6.95, "(b)", pos="right", gap=0)
