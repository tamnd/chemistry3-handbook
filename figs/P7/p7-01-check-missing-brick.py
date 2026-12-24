"""P7, Chapter 1, fig:mob-check-missing-brick. Three limits, and a fourth to find."""

from _p7 import STRUT, page, tint
from _p7_numbers import MOLAR

from chb.figlib import figure

WALLS = ((r"\mathrm{KCl}", "K+", "Cl-"), (r"\mathrm{KNO_3}", "K+", "NO3-"), (r"\mathrm{NaCl}", "Na+", "Cl-"))
HEIGHTS = [round(MOLAR[a] + MOLAR[b], 1) for _, a, b in WALLS]
assert HEIGHTS == [150.0, 145.1, 126.4]
assert abs(HEIGHTS[2] + HEIGHTS[1] - HEIGHTS[0] - (MOLAR["Na+"] + MOLAR["NO3-"])) < 1e-9


@figure("p7-01-check-missing-brick", size=(4.8, 2.3), kind="drawing",
        alt="Four columns. Potassium chloride is 150.0 high, potassium nitrate 145.1 and sodium chloride 126.4. The fourth, "
            "sodium nitrate, has a dashed outline without a top and a question mark.")
def missing(c):
    page(c, 4.8, 2.3)
    k, y0 = 3.9 / 150, 0.95
    for j, ((name, _, _), h) in enumerate(zip((*WALLS, (r"\mathrm{NaNO_3}", "", "")), (*HEIGHTS, None), strict=True)):
        x0 = 1.0 + 2.85 * j
        x1, m = x0 + 1.5, x0 + 0.75
        if h:
            y1 = y0 + k * h
            c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.9, fill=tint("#6B7280", 0.8))
            c.text((m, y1), STRUT + f"{h:.1f}", pos="above", gap=1)
        else:
            c.path([(x0, y0 + 4.2), (x0, y0), (x1, y0), (x1, y0 + 4.2)], width=0.9, dash="dashed")
            c.text((m, y0 + 1.9), "?", size="large")
        c.label((m, y0 - 0.42), name, pos="center")
    c.segment((0.5, y0), (11.7, y0), width=0.8)
