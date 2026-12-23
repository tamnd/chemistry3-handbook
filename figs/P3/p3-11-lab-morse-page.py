"""P3, Chapter 11, fig:osm-lab-morse. A page of the osmotic pressures of cane sugar that Morse published in 1914."""

from _p3_11 import MORSE, page, words

from chb.figlib import FULL, figure, table


@figure("p3-11-lab-morse-page", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="A table with ten rows for cane sugar from 0.1 to 1 mole in a kilogram of water: the volume of the solution, the lowering of the freezing point and the osmotic pressure in atmospheres at 0, 25 and 80 degrees. At 1 mole they are 24.8, 27.1 and 28.8 atmospheres.")
def morse(c):
    page(c, FULL, 3.5)
    rows = []
    for r, v, low in zip(MORSE["pressure"], MORSE["volume"], MORSE["lowering"]):
        hot = r.get("p_80C")
        rows.append([f"{r['molality']:.1f}", f"{v:.1f}", f"{low:.3f}", f"{r['p_0C']:.3f}", f"{r['p_25C']:.3f}", f"{hot:.3f}" if hot else ""])
    assert len(rows) == 10 and rows[-1][3:5] == ["24.826", "27.053"], rows
    t = table.Table(c, rows, head=["mol/kg", "volume, mL", "lowering, K", "0 °C", "25 °C", "80 °C"], widths=[1.9, 2.5, 2.6, 2.05, 2.05, 2.05], height=0.7, at=(0.15, 8.0), align=["center"] * 6)
    assert rows[-1][5] == "28.818"
    t.rule(2)
    words(c, 10.2, 8.4, "osmotic pressure in atm", "mutedtext")
