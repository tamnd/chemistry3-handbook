"""S13, Chapter 4, fig:iso-lab-four-spectra. Four mass spectra for the lab on paper: neon, magnesium, copper and lead."""

from _s13 import page
from _s13_04 import ISO, bars

from chb.figlib import FULL, figure

SHARES = {"Ne": (90.5, 0.3, 9.2), "Mg": (79.0, 10.0, 11.0), "Cu": (69.2, 30.8), "Pb": (1.4, 24.1, 22.1, 52.4)}
for _s, _row in SHARES.items():
    assert round(sum(_row), 1) == 100 and all(abs(a - b) <= 0.0501 for a, (*_, b) in zip(_row, ISO[_s], strict=True)), _s
MEANS = {s: sum(round(m, 2) * q for (_, m, _), q in zip(ISO[s], row, strict=True)) / 100 for s, row in SHARES.items()}
WHOLE = {s: sum(a * q for (a, *_), q in zip(ISO[s], row, strict=True)) / 100 for s, row in SHARES.items()}
assert {s: f"{v:.2f}" for s, v in MEANS.items()} == {"Ne": "20.18", "Mg": "24.31", "Cu": "63.55", "Pb": "207.22"}
assert {s: f"{v:.2f}" for s, v in WHOLE.items()} == {"Ne": "20.19", "Mg": "24.32", "Cu": "63.62", "Pb": "207.24"}
PANELS = (("Ne", 18.6, 23.4, (20, 21, 22), 0.5, 5.6), ("Mg", 22.6, 27.4, (24, 25, 26), 7.4, 5.6),
          ("Cu", 61.6, 66.4, (63, 65), 0.5, 1.0), ("Pb", 203, 209, (204, 206, 207, 208), 7.4, 1.0))


@figure("s13-04-lab-four-spectra", size=(FULL, 3.6), kind="graph",
        alt="Four mass spectra. Neon: 90.5 percent at 20, 0.3 at 21 and 9.2 at 22. Magnesium: 79.0 at 24, 10.0 at 25 and 11.0 at 26. Copper: 69.2 at 63 "
            "and 30.8 at 65. Lead: 1.4 at 204, 24.1 at 206, 22.1 at 207 and 52.4 at 208.")
def four(c):
    page(c, FULL, 3.6)
    for s, lo, hi, ticks, x, y in PANELS:
        bars(c, s, (x + 0.5, y, x + 5.6, y + 2.7), lo, hi, ticks, shares=SHARES[s], w=0.45, name=False)
        c.label((x + 5.4, y + 2.95), rf"\mathrm{{{s}}}", pos="center", size="large")
