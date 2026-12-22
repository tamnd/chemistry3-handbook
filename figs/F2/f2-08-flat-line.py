"""F2, Chapter 8, fig:dis-flat-line. Salt water: the temperature at the arm, and an estimate of the temperature in the flask."""

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

WATER_G, SALT_G = 110.0, 10.0
KB = 0.51                                                       # K kg/mol, water


def flask(v):
    """The boiling point in the flask after v mL have come over: two ions for each NaCl, as in a thin solution."""
    return 100 + 2 * KB * (SALT_G / 58.44) / ((WATER_G - v) / 1000)


assert round(flask(0) - 100, 1) == 1.6 and round(flask(80) - 100, 1) == 5.8
assert SALT_G / 30 < 0.36                                      # still less than what dissolves at 20 degrees


@figure("f2-08-flat-line", size=(WIDE, 2.5), kind="graph",
        alt="Temperature against the volume collected. The line for the thermometer at the arm goes up at once to 100 degrees and stays there until 80 millilitres are over. "
            "The dashed line for the liquid in the flask starts at 101.6 degrees and climbs to 105.8 degrees.")
def flat_line(c):
    f = ph.Frame(c, (0, 90), (96, 107), box=(0, 0, 8.0, 4.4))
    f.axes("", "", "mL", "", xticks=(0, 20, 40, 60, 80), yticks=(96, 98, 100, 102, 104, 106), xticklabels=("0", "20", "40", "60", "80"),
           yticklabels=("96", "98", "100", "102", "104", "106"))
    c.text(f(0, 107) + (0.2, 0.3), "temperature, °C", pos="right")
    c.text(f(90, 96) + (0, -0.75), "volume collected, mL", pos="left")
    c.curve([f(0.4, 96.0), f(0.7, 98.6), f(1.4, 99.8), f(3, 100), f(80, 100)], color="series1", width=1.6)
    c.curve([f(v, flask(v)) for v in range(0, 81, 2)], color="series2", dash="dashed")
    c.text(f(42, 99.5), "at the arm", pos="below", color="series1")
    c.text(f(40, 103.0), "in the flask", pos="above", color="series2")
