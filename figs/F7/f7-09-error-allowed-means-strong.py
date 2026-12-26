"""F7, Chapter 9, fig:see-allowed. Measured strengths of allowed infrared bands of three gases."""

from _f7 import page, row
from _f7_08 import formula
from _f7_09 import INFRARED, lights, read, square, tint

from chb.figlib import FULL, figure

GROUPS = {"H2O": "C2v", "NH3": "C3v", "CH4": "Td"}


@figure("f7-09-error-allowed-means-strong", size=(FULL, 2.9), kind="graph",
        alt="Bars for the strengths of nine allowed infrared bands in kilometres per mole. Water: 62.5 at 1595, 2.9 at 3657, 41.7 at 3756. Ammonia: 138 at 950, 28.2 at 1627, 7.1 at 3337, 4.3 at 3444. Methane: 33.4 at 1306 and 69.7 at 3019.")
def bars9(c):
    page(c, FULL, 2.9)
    k, x = 0, 1.0
    y0, high = 1.75, 4.6 / 140
    for name, g in GROUPS.items():
        lines = sorted((float(r["wavenumber_cm-1"]), r["row"], float(r["strength_km_mol-1"])) for r in read("fundamentals", "strengths") if r["molecule"] == name)
        first = x
        for v, r, s in lines:
            assert r in lights(g)[0]
            square(c, (x - 0.38, y0), (x + 0.38, y0 + high * s), color=INFRARED, fill=tint(INFRARED, 0.6), width=1.0)
            c.text((x, y0 + high * s + 0.25), f"{s:g}", size="small")
            c.label((x, y0 - 0.32), row(r), pos="center", size="small")
            c.text((x, y0 - 0.78), f"{v:.0f}", size="tiny", color="mutedtext")
            k, x = k + 1, x + 1.28
        c.label(((first + x - 1.28) / 2, 0.35), formula(name), pos="center")
        x += 0.55
    c.segment((0.4, y0), (13.1, y0), width=1.0)
    c.text((13.1, 7.0), "strength in kilometres per mole", pos="left", gap=0, size="small", color="mutedtext")
    assert k == 9
