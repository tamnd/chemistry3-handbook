"""P1, Chapter 5, fig:lin-each-ruler. The end of Balmer's series from each line of four observers of the 19th century,
as printed in Balmer's table, and again after each observer is corrected with his own line of calcium."""

import csv
from pathlib import Path

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = list(csv.DictReader(Path("data/P1/balmer-1885/extract/lines.csv").read_text(encoding="utf-8").splitlines()))
WHO = ("Van der Willigen", "Ångström", "Mascart", "Ditscheiner")
CALCIUM, TODAY = 396.847, 364.60                        # nm in air, sansonetti2005


def ends(who):
    """The end of the series in nm from each hydrogen line of one observer, and his line of calcium."""
    mine = [r for r in ROWS if r["observer"] == who]
    h = [float(r["wavelength_1e-7mm"]) / 10 * (1 - 4 / int(r["m"]) ** 2) for r in mine if r["element"] == "H"]
    return h, next(float(r["wavelength_1e-7mm"]) / 10 for r in mine if r["element"] == "Ca")


RAW = {who: ends(who)[0] for who in WHO}
DONE = {who: [x * CALCIUM / ends(who)[1] for x in ends(who)[0]] for who in WHO}
mean = {who: sum(v) / len(v) for who, v in RAW.items()}
right = {who: sum(v) / len(v) for who, v in DONE.items()}
assert [round(mean[w], 3) for w in WHO] == [364.782, 364.559, 364.484, 364.446]
assert [round(right[w], 2) for w in WHO] == [364.52, 364.59, 364.60, 364.60]


@figure("p1-05-each-ruler", size=(FULL, 2.5), kind="graph",
        alt="Two graphs with four rows, one row for each observer, and a scale from 364.4 to 364.8 nanometres. On the left "
            "the dots of each observer stand close together, but the groups are far apart: Van der Willigen at 364.78, "
            "Ångström at 364.56, Mascart at 364.48 and Ditscheiner at 364.45. On the right the groups of Ångström, Mascart "
            "and Ditscheiner stand on the dashed line at 364.60, and that of Van der Willigen lies left of it.")
def each_ruler(c):
    for k, (title, data) in enumerate((("as in the table", RAW), ("corrected with calcium", DONE))):
        x0 = 3.1 + 6.0 * k
        f = ph.Frame(c, (364.38, 364.84), (0, 4.2), box=(x0, 0, x0 + 5.4, 3.7))
        c.segment(f(TODAY, 0), f(TODAY, 4.2), color="ink", dash="dashed", width=0.7)
        c.segment(f(364.38, 0), f(364.84, 0), color="ink", width=0.7)
        for t in (364.4, 364.5, 364.6, 364.7, 364.8):
            c.segment(f(t, 0), f(t, -0.08), color="ink", width=0.7)
            c.text(f(t, -0.08), f"{t:.1f}", pos="below", gap=2, size="footnotesize")
        c.text((x0 + 2.7, 3.8), title, pos="above", gap=2)
        c.text((x0 + 2.7, -0.62), "end of the series in nm", pos="below", gap=2, size="footnotesize")
        for i, who in enumerate(WHO):
            y = 3.6 - i
            c.segment(f(364.38, y), f(364.84, y), color="muted", width=0.4)
            c.points([f(x, y) for x in data[who]], color="accent", r=2.4)
            if k == 0:
                c.text((x0, f(364.4, y)[1]), who, pos="left", gap=6)
