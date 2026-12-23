"""Q1, Chapter 4, fig:vib-rest-costs-energy. The mean energy of motion and of the spring for a bell curve in H2, against its spread, and their sum."""

from _q1_04 import HBAR, INK, KINETIC, MOST, NA, POTENTIAL, TOTAL, U, frame, page, red, spread, stiff, text

from chb.figlib import figure

H = 2.8
M, K, BEST = red("H2") * U, stiff("H2"), spread("H2")
motion = lambda s: HBAR ** 2 / (8 * M * (s * 1e-12) ** 2) * NA / 1000
spring = lambda s: K * (s * 1e-12) ** 2 / 2 * NA / 1000
total = lambda s: motion(s) + spring(s)
assert round(motion(BEST), 1) == round(spring(BEST), 1) == 13.2 and all(total(BEST) < total(BEST + d) for d in (-0.2, 0.2))


@figure("q1-04-rest-costs-energy", size=(MOST, H), kind="graph",
        alt="Three curves against the spread of the bond from 3 to 20 picometres. The energy of motion falls steeply. The energy of the spring climbs. Their sum has its lowest point at 8.72 picometres and 26.3 kilojoules "
            "per mole, where the two parts are equal, 13.2 each.")
def costs(c):
    page(c, MOST, H)
    f = frame(c, (0, 20), (0, 80), (1.15, 0.95, 10.9, 6.2))
    f.axes(r"\mathrm{spread}", r"\mathrm{energy}", r"\mathrm{pm}", r"\mathrm{kJ/mol}", xticks=(0, 5, 10, 15, 20), yticks=(0, 20, 40, 60, 80), over=(0.15, 0.25))
    f.curve(motion, 3.545, 20, color=KINETIC, width=1.8, dash="dashed")
    f.curve(spring, 0, 20, color=POTENTIAL, width=1.8)
    f.curve(total, 3.66, 19.95, color=TOTAL, width=2.0)
    c.segment(f(BEST, 0), f(BEST, total(BEST)), color=INK, width=0.6, dash="dashed")
    c.point(f(BEST, total(BEST)), color=TOTAL, r=2.4)
    c.point(f(BEST, motion(BEST)), color=TOTAL, r=2.0)
    text(c, *f(9.4, 45), "8.72 pm, 26.3 kJ/mol", INK)
    c.segment(f(BEST, 41.5), f(BEST, total(BEST) + 2), color=INK, width=0.5)
    text(c, *f(15, 9.5), "motion", KINETIC)
    text(c, *f(17.6, 44), "spring", POTENTIAL, "right", gap=2)
    text(c, *f(16.0, 56), "sum", TOTAL, "left", gap=3)
