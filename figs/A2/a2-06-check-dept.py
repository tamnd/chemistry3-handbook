"""A2, Chapter 6, fig:cnm-check-dept. The four lines of an alcohol C5H12O (60.97, 41.75, 24.83 and 22.68 ppm, a list of PubChem) as three traces, drawn
from the rules of DEPT with all lines at one height."""

from _a2 import CARBON, page
from _a2_06 import AXIS, tags, words
from _a2_spectra import Sheet

from chb.figlib import FULL, figure

H = 2.75
LINES = ((60.97, 2), (41.75, 2), (24.83, 1), (22.68, 3))


@figure("a2-06-check-dept", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Three traces. All carbon atoms: lines at 60.97, 41.75, 24.83 and 22.68. DEPT-90: only the line at 24.83. DEPT-135: the lines at 60.97 and 41.75 point down, those at 24.83 and 22.68 up.")
def check_dept(c):
    page(c, FULL, H)
    for y, name, rule in ((4.95, "all carbon atoms", (1, 1, 1, 1)), (3.6, "DEPT-90", (0, 1, 0, 0)), (1.95, "DEPT-135", (0, 1, -1, 1))):
        s = Sheet(c, (3.4, 13.06, y, y + 0.85), 80, 0, "carbon", (), "", CARBON, mark=False)
        for v, h in LINES:
            if rule[h]:
                s.bar(v, rule[h], width=1.6)
        words(c, 0.2, y + 0.4, name, pos="right", gap=0)
        if y > 4:
            tags(s, [v for v, _ in LINES], 1.0, [f"{v:.2f}" for v, _ in LINES], up=0.55)
    Sheet(c, (3.4, 13.06, 1.0, 1.0), 80, 0, "carbon", (80, 60, 40, 20, 0), AXIS, CARBON, mark=False, gap=0.8)
