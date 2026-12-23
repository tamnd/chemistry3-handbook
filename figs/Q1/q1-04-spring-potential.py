"""Q1, Chapter 4, fig:vib-spring-potential. The energy and the force of the bond in HCl as a perfect spring of 516 N/m, with two turning points."""

from _q1_04 import FILL, INK, KINETIC, MOST, NA, POTENTIAL, TOTAL, frame, math, np, page, stiff, text, tint

from chb.figlib import figure

H = 2.6
K = stiff("HCl")
energy = lambda x: 0.5 * K * (x * 1e-12) ** 2 * NA / 1000         # kJ/mol at x pm
force = lambda x: -K * x * 1e-12 * 1e9                             # nN
E = 60.0
TURN = math.sqrt(E / energy(1.0))
assert abs(energy(TURN) - E) < 1e-9 and round(energy(20)) == 62


@figure("q1-04-spring-potential", size=(MOST, H), kind="graph",
        alt="Left, a parabola of the energy against the distance from the lowest point. A level line at 60 kilojoules per mole cuts it at two turning points, 20 picometres to each side. Between them the energy of motion "
            "is the gap between the line and the parabola. Right, the force: a straight line that falls through zero.")
def spring(c):
    page(c, MOST, H)
    f = frame(c, (-30, 30), (0, 140), (0.95, 0.95, 6.2, 5.75))
    f.axes("x", r"\mathrm{energy}", r"\mathrm{pm}", r"\mathrm{kJ/mol}", xticks=(-30, -20, -10, 0, 10, 20, 30), xticklabels=["-30", "", "", "0", "", "", "30"], yticks=(0, 50, 100), over=(0.1, 0.25))
    xs = np.linspace(-TURN, TURN, 80)
    c.path([f(x, energy(x)) for x in xs] + [f(TURN, E), f(-TURN, E)], closed=True, color=None, fill=tint(KINETIC, 0.86), layer=FILL)
    f.curve(energy, -30, 30, color=POTENTIAL, width=1.8)
    c.segment(f(-TURN, E), f(TURN, E), color=TOTAL, width=1.4)
    for s in (-1, 1):
        c.point(f(s * TURN, E), color=TOTAL, r=2.2)
    c.arrow(f(0, 1), f(0, E - 1), color=KINETIC, width=1.2, both=True)
    text(c, *f(1.5, 34), "motion", KINETIC, "right", gap=1)
    text(c, *f(0, E), "turning points", INK, "above", gap=3)
    g = frame(c, (-30, 30), (-16, 16), (8.0, 0.95, 11.6, 5.75))
    g.axes("x", r"\mathrm{force}", r"\mathrm{pm}", r"\mathrm{nN}", xticks=(-30, 0, 30), yticks=(-10, 0, 10), over=(0.1, 0.25))
    c.segment(g(-30, 0), g(30, 0), color=INK, width=0.6)
    g.curve(force, -30, 30, color=KINETIC, width=1.8)
    for x in (-20, 20):
        c.arrow(g(x, force(x)), g(x + (12 if x < 0 else -12), force(x)), color=INK, width=1.1)
    text(c, *g(-7, 10.3), "push", INK, "right", gap=1)
    text(c, *g(7, -10.3), "pull", INK, "left", gap=1)
