"""P3, Chapter 6, fig:gib-water-below-four. The first degrees: the volume falls and pressed water gains entropy."""

from _p3_06 import ENTROPY, HEAT, STOCK, area, dot, page, ph, say, table

from chb.figlib import FULL, figure

H = 2.8
LOW, HIGH = (table(f"water-squeezed/extract/water-{p}bar.csv") for p in (1, 100))
T = LOW["t_C"][:10]
V = LOW["V_cm3_mol"][:10]
GAIN = [1000 * (HIGH["S_J_molK"][i] - LOW["S_J_molK"][i]) for i in range(10)]              # thousandths of J/K
assert T[0] == 1 and T[9] == 10 and [round(GAIN[t - 1], 1) for t in (2, 4, 10)] == [2.8, -2.8, -17.7]
assert min(V) == V[3]


@figure("p3-06-water-below-four", size=(FULL, H), kind="graph",
        alt="(a) The volume of one mole of water at 1 bar from 1 to 10 degrees Celsius: it falls to a lowest value at 4 degrees and climbs after it. (b) The change of the entropy from 1 to 100 bar: plus 5.7 thousandths of a "
            "joule per kelvin at 1 degree, zero at 3 degrees, minus 17.7 at 10 degrees. Shaded are the degrees up to 4 in (a) and up to 3 in (b).")
def first_degrees(c):
    page(c, FULL, H)
    a = ph.Frame(c, (0, 10.5), (18.0152, 18.0212), box=(1.55, 0.85, 5.7, 6.0))
    area(c, a, [(0, 18.0152), (4, 18.0152), (4, 18.0212), (0, 18.0212)], HEAT, 0.9)
    a.axes("t", "V", r"^\circ\mathrm{C}", r"\mathrm{cm^3}", xticks=(0, 2, 4, 6, 8, 10), yticks=(18.016, 18.018, 18.020), yticklabels=("18.016", "18.018", "18.020"), over=0.25, grid=False)
    a.curve((T, V), color=STOCK)
    for t, v in zip(T, V, strict=True):
        dot(c, a(t, v), STOCK, 0.07)
    say(c, *a(2.0, 18.0193), "shrinks", HEAT)
    say(c, *a(6.0, 18.0193), "swells", STOCK)
    b = ph.Frame(c, (0, 10.5), (-20, 8), box=(8.6, 0.85, 12.6, 6.0))
    area(c, b, [(0, -20), (3, -20), (3, 8), (0, 8)], HEAT, 0.9)
    b.axes("t", r"\Delta S", r"^\circ\mathrm{C}", r"\mathrm{mJ/K}", xticks=(2, 4, 6, 8, 10), yticks=(-20, -10, 0, 5), over=0.25, grid=False, xat=0)
    b.curve((T, GAIN), color=ENTROPY)
    for t, s in zip(T, GAIN, strict=True):
        dot(c, b(t, s), ENTROPY, 0.07)
    say(c, *b(1.5, -6.0), "gains", ENTROPY, size="footnotesize")
    say(c, *b(7.6, -4.5), "loses", ENTROPY, size="footnotesize")
    say(c, 0.0, 6.65, "(a)", pos="right", gap=0)
    say(c, 7.0, 6.65, "(b)", pos="right", gap=0)
