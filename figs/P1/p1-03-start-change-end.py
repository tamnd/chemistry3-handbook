"""P1, Chapter 3, fig:lim-start-change-end. The table start, change, end of glass 5 as bars."""

from _p1_03 import ACID, CO2, FOAM, SALT, SODA, SODA_G, WATER, molar, times

from chb.figlib import FULL, figure, tint

LEFT, RIGHT = FOAM
MASS = {"NaHCO3": SODA_G, "C6H8O7": 3.00}
RUNS = 1000 * times(MASS, LEFT)                                          # mmol
START = {s: 1000 * MASS.get(s, 0) / molar(s) for s in (*LEFT, *RIGHT)}
CHANGE = {**{s: -n * RUNS for s, n in LEFT.items()}, **{s: n * RUNS for s, n in RIGHT.items()}}
END = {s: abs(START[s] + CHANGE[s]) for s in START}
assert [round(v, 3) for v in START.values()] == [23.808, 15.615, 0, 0, 0]
assert [round(v, 3) for v in CHANGE.values()] == [-23.808, -7.936, 23.808, 23.808, 7.936]
assert [round(v, 3) for v in END.values()] == [0, 7.679, 23.808, 23.808, 7.936]
assert [round(v * molar(s) / 1000, 3) for s, v in END.items()] == [0, 1.475, 1.048, 0.429, 2.048]

ALT = ("Three rows of bars in mmol for soda, acid, carbon dioxide, water and citrate. Start: 23.808, 15.615, 0, 0, 0. "
       "Change: minus 23.808, minus 7.936, plus 23.808, plus 23.808, plus 7.936. End: 0, 7.679, 23.808, 23.808, 7.936.")


@figure("p1-03-start-change-end", size=(FULL, 3.0), alt=ALT, kind="graph")
def start_change_end(c):
    step, w, k = 2.35, 1.1, 0.062
    cols = (("NaHCO3", SODA, "soda"), ("C6H8O7", ACID, "acid"), ("CO2", CO2, "$\\mathrm{CO_2}$"), ("H2O", WATER, "water"),
            ("Na3C6H5O7", SALT, "citrate"))
    for j, (s, colour, name) in enumerate(cols):
        c.text((2.4 + step * j, 7.55), name, color=colour)
    for row, y, values in (("start", 5.2, START), ("change", 2.95, CHANGE), ("end", 0, END)):
        c.text((0, y + 0.3 if row != "change" else y), row, pos="right", gap=0)
        c.segment((1.5, y), (2.4 + 4 * step + 0.9, y), width=0.8)
        for j, (s, colour, _) in enumerate(cols):
            x, v = 2.4 + step * j, values[s]
            if abs(v) > 0.005:
                h = (0.5 if row == "change" else 1) * k * v
                c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], closed=True, color=colour,
                       width=0.8, fill="white" if row == "change" and v < 0 else tint(colour, 0.5))
            else:
                h, v = 0, 0
            sign = "$-$" if v < 0 else "+" if row == "change" else ""
            c.text((x, y + h + (0.24 if h >= 0 else -0.24)), f"{sign}{abs(v):.3f}" if v else "0", color=colour)
