"""S13, Chapter 10, fig:tre-radius-against-number. The radii of the first 38 elements: a saw with its peaks at the alkali metals."""

from _s13_10 import ALONG, DOWN, RADIUS, Z

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NAMES = [s for s, z in Z.items() if z <= 38]
PEAKS = [s for a, s, b in zip(NAMES, NAMES[1:], NAMES[2:], strict=False) if RADIUS[a] < RADIUS[s] > RADIUS[b] and RADIUS[s] > 125 and s != "Cu"]
assert PEAKS == ["Li", "Na", "K", "Rb"] and [Z[s] for s in PEAKS] == [3, 11, 19, 37]


@figure("s13-10-radius-against-number", size=(FULL, 2.7), kind="graph",
        alt="The radius in picometres against the proton number from 1 to 38. The line has four peaks: lithium 128, sodium 166, potassium 203 and rubidium 220, at the numbers 3, 11, 19 and "
            "37. After each peak it falls, first fast and then slowly. The peaks get higher.")
def saw(c):
    f = ph.Frame(c, (0, 39), (0, 250), box=(0, 0, 10.6, 4.3))
    f.axes("Z", r"\text{radius}", "", "pm", xticks=range(0, 39, 5), yticks=range(0, 251, 50), grid=False)
    f.curve(([Z[s] for s in NAMES], [RADIUS[s] for s in NAMES]), color=ALONG, width=1.0)
    for s in NAMES:
        c.point(f(Z[s], RADIUS[s]), color=DOWN if s in PEAKS else ALONG, r=2.6 if s in PEAKS else 1.5)
    for s in PEAKS:
        c.label(f(Z[s], RADIUS[s]), rf"\mathrm{{{s}}}\ {RADIUS[s]}", pos="above", gap=3, color=DOWN)
    for s, p in (("He", "below"), ("F", "below"), ("Cl", "below"), ("Ga", "above"), ("Kr", "below")):
        c.label(f(Z[s], RADIUS[s]), rf"\mathrm{{{s}}}", pos=p, gap=3, size="footnotesize")
