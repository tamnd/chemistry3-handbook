"""Q2, Chapter 7, fig:cnf-turns. The curve of butane that was fitted to measurements (cccbdbrotation2022) and the energies by GFN2-xTB at held angles. Data: data/Q2/butane-turn, cheap.csv."""
from _q2_07 import EXACT, FULL, INK, XTB, chain, computed, figure, fitted, graph, held, molecule, np, page, through, words


@figure("q2-07-butane-turns", size=(FULL, 3.4), aspect="auto", kind="energy-profile",
        alt="A graph with the angle of the middle bond of butane from minus 180 to 180 degrees and the energy from 0 to 22 kJ/mol. A black line with valleys at both ends, anti, and at plus and minus 65 degrees, gauche, has its top at 0 degrees with 17. Open teal circles reach 21 at the top, and only 11 at the two passes at the sides, where the line has 15. A red dot on the line at 90 degrees belongs to the carbon chain drawn beside it.")
def turns(c):
    page(c, FULL, 3.4)
    f = graph(c, (1.0, 1.15, 9.6, 7.7), (-180, 180), (0, 22), range(-180, 181, 60), range(0, 21, 5), "angle of the middle bond, degrees", "energy above anti, kJ/mol")
    through(c, f, [(a, fitted(a)) for a in np.linspace(-180, 180, 181)], color=INK, width=1.8)
    computed(c, [f(a, e) for a, e in held("GFN2")], color=XTB)
    c.circle(f(90, fitted(90)), 0.15, color=EXACT, fill=EXACT, width=0.5)
    words(c, *f(-147, 1.3), "anti")
    words(c, *f(147, 1.3), "anti")
    words(c, *f(65, 1.3), "gauche")
    words(c, *f(-65, 1.3), "gauche")
    molecule(c, chain((90,)), (11.6, 4.6), scale=0.72, turn=75, tilt=12)
    words(c, 11.6, 2.75, "held at 90°", color=EXACT)
    words(c, 11.6, 6.6, "the four carbon atoms")
