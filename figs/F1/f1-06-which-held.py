"""F1, Chapter 6, fig:var-which-held. Five experiments, what each one holds, and the slope that it measures."""

from _f1_06 import HOLD_P, HOLD_T, HOLD_V

from chb.figlib import FULL, figure, table

ROWS = (("a steel flask of gas lies in the sun", "$V$", r"$(\partial p/\partial T)_V$", HOLD_V),
        ("a heater warms a gas in a steel flask", "$V$", r"$(\partial U/\partial T)_V = C_V$", HOLD_V),
        ("a balloon lies in the sun", "$p$", r"$(\partial V/\partial T)_p$", HOLD_P),
        ("a heater warms water in an open cup", "$p$", r"$(\partial H/\partial T)_p = C_p$", HOLD_P),
        ("a gas is pressed slowly in a bath", "$T$", r"$(\partial p/\partial V)_T$", HOLD_T))


@figure("f1-06-which-held", size=(FULL, 2.1), kind="drawing",
        alt="A table of five experiments. A gas in a steel flask in the sun, and a heater in such a flask: the volume is "
            "held. A balloon in the sun, and a heater in an open cup of water: the pressure is held. A gas that is pressed slowly in a "
            "bath: the temperature is held. The last column has the slope that belongs to each.")
def which_held(c):
    t = table.Table(c, [r[:3] for r in ROWS], head=("experiment", "held", "slope"), widths=(7.2, 1.5, 4.5), align=("left", "center", "center"), height=0.7)
    for i, row in enumerate(ROWS):
        t.tint(row=i, col=(1, 2), color=row[3])
