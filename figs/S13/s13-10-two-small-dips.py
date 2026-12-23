"""S13, Chapter 10, fig:tre-two-small-dips. The first price along row 2, with the dips at boron and at oxygen."""

from _s13_10 import ALONG, PRICE, ROWS, Z

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

DIP = "#B3471B"
for _row in (2, 3):
    _v = [PRICE[s] for s in ROWS[_row]]
    assert [ROWS[_row][i] for i in range(1, 8) if _v[i] < _v[i - 1]] == {2: ["B", "O"], 3: ["Al", "S"]}[_row]


@figure("s13-10-two-small-dips", size=(WIDE, 2.7), kind="graph",
        alt="The first ionization energy in electronvolts along row 2. Lithium 5.4, beryllium 9.3, boron 8.3, carbon 11.3, nitrogen 14.5, oxygen 13.6, fluorine 17.4, neon 21.6. The line climbs, "
            "but at boron and at oxygen it goes down by one step.")
def dips(c):
    f = ph.Frame(c, (2.4, 10.6), (0, 25), box=(0, 0, 7.6, 4.3))
    f.axes("Z", r"E_1", "", "eV", xticks=range(3, 11), yticks=range(0, 26, 5), grid=False)
    names = ROWS[2]
    f.curve(([Z[s] for s in names], [PRICE[s] for s in names]), color=ALONG, width=1.0)
    for s in names:
        dip = s in ("B", "O")
        c.point(f(Z[s], PRICE[s]), color=DIP if dip else ALONG, r=3.0 if dip else 2.2)
        c.label(f(Z[s], PRICE[s]), rf"\mathrm{{{s}}}\ {PRICE[s]:.1f}", pos="below" if dip else "right" if s == "Li" else "above left", gap=2, color=DIP if dip else "ink", size="footnotesize")
