"""O1, Chapter 5, fig:trn-six-stops. The six stops of the middle bond of butane, with the name and the energy of each."""

from _o1_05 import BOTH, BUTANE, CHEAP, DEAR, GAUCHE, TOP, circle, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
HIGH = 1.95
STOPS = ((0, "eclipsed", BOTH), (60, "gauche", GAUCHE), (120, "eclipsed", TOP), (180, "anti", 0), (240, "eclipsed", TOP), (300, "gauche", GAUCHE))


@figure("o1-05-six-stops", size=(FULL, HIGH), aspect="auto", kind="structure",
        alt="Six Newman circles of butane at the turn angles 0, 60, 120, 180, 240 and 300 degrees. Their energies are 19, 3.8, 16, "
            "0, 16 and 3.8 kilojoules per mole. The names are eclipsed, gauche, eclipsed, anti, eclipsed and gauche.")
def six_stops(c):
    page(c, FULL, HIGH)
    for k, (angle, name, energy) in enumerate(STOPS):
        x = 1.15 + 2.23 * k
        hill = angle % 120 == 0
        circle(c, (x, 3.35), *BUTANE, angle, r=0.32, reach=0.68, back_color=DEAR if hill else None)
        words(c, x, 1.55, rf"${angle}^\circ$")
        words(c, x, 1.0, name)
        words(c, x, 0.4, rf"\textbf{{{energy:.3g}}} kJ/mol", color=DEAR if hill else CHEAP)
