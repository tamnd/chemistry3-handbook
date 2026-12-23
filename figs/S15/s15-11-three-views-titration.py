"""S15, Chapter 11, fig:bur-three-views-titration. The titration of hydrochloric acid in the three views."""

from _s15_11 import FAINT, MARK, drop, flask, ion

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("s15-11-three-views-titration", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="A titration in three views. What you see: a drop falls into a flask with a pale pink liquid. What the particles do: an H+ ion and an OH- ion meet and become one molecule of water, and Na+ and Cl- stay beside them. What the symbols say: H+ + OH- gives H2O, and n of HCl equals n of NaOH.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    flask(see, 5.0, 2.3, 2.1, 1.1, FAINT)
    drop(see, 5.0, 8.05, 0.25)
    see.text((5.0, 1.2), "the pink stays", pos="center")
    ion(do, 2.5, 6.9, "H+", 0.75)
    ion(do, 6.6, 6.9, "OH-", 0.7)
    do.arrow((4.6, 6.0), (4.6, 4.3), color=MARK, width=1.4)
    ch.molecule(do, (4.6, 3.4), "H2O", r=0.7)
    ion(do, 1.6, 1.4, "Na+", 0.65)
    ion(do, 8.2, 1.6, "Cl-", 0.65)
    symbols.label((5.0, 7.4), r"\mathrm{H^+ + OH^-}", pos="center")
    symbols.label((5.0, 6.2), r"\rightarrow \mathrm{H_2O}", pos="center")
    symbols.text((5.0, 3.6), "at this point:", pos="center", color=MARK)
    symbols.label((5.0, 2.4), r"n(\mathrm{HCl})", pos="center")
    symbols.label((5.0, 1.3), r"= n(\mathrm{NaOH})", pos="center")
