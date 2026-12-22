"""F1, Chapter 6, fig:var-ans-heat-over-t. The heat on two ways between the same states, and the same heat divided by the temperature."""

import math

from _f1_06 import HOLD_P, HOLD_T, HOLD_V

from chb.figlib import FULL, figure, tint

RJ, TB = 8.31446261815324, 298.15
Q = {"A": ((RJ * TB * math.log(2), HOLD_T),), "B": ((2.5 * RJ * TB, HOLD_P), (-1.5 * RJ * TB, HOLD_V))}
S = {"A": ((RJ * math.log(2), HOLD_T),), "B": ((2.5 * RJ * math.log(2), HOLD_P), (-1.5 * RJ * math.log(2), HOLD_V))}
assert [round(q) for q, _ in Q["A"] + Q["B"]] == [1718, 6197, -3718]
assert [round(q, 3) for q, _ in S["A"] + S["B"]] == [5.763, 14.408, -8.645]
assert math.isclose(sum(q for q, _ in S["B"]), S["A"][0][0]) and round(sum(q for q, _ in Q["B"])) == 2479


@figure("f1-06-ans-heat-over-t", size=(FULL, 2.0), kind="graph",
        alt="Two pairs of bars. On the left the heat: way A takes 1718 joules, way B takes 6197 joules and gives 3718 back, and 2479 stay. The "
            "two totals differ. On the right the heat over the temperature: way A has 5.763 joules per kelvin, way B gains 14.408 and "
            "loses 8.645, and 5.763 stay. The two totals are equal.")
def heat_over_t(c):
    for x0, data, unit, scale, digits, head in ((0.0, Q, "J", 6.2 / 6197, 0, "heat"), (9.6, S, "J/K", 6.2 / 14.408, 3, "heat over temperature")):
        c.text((x0, 5.3), head, pos="right", gap=0)
        for way, y in (("A", 3.9), ("B", 1.9)):
            c.text((x0 - 0.2, y + 0.35), way, pos="left", gap=0)
            at = 0.0
            for k, (q, color) in enumerate(data[way]):
                a, b, low = at * scale, (at + q) * scale, y - 0.85 * k
                c.polygon([(x0 + a, low), (x0 + b, low), (x0 + b, low + 0.7), (x0 + a, low + 0.7)], fill=tint(color, 0.7), color=color, width=0.8)
                sign = "+" if q > 0 else "−"
                c.text((x0 + (a + b) / 2, low + 0.35), f"{sign}{abs(q):.{digits}f}", pos="center", color=color, size="footnotesize")
                at += q
            low = y - 0.85 * (len(data[way]) - 1)
            c.segment((x0 + at * scale, low - 0.12), (x0 + at * scale, low + 0.82), width=1.6)
            c.text((x0 + at * scale, low - 0.2), f"{at:.{digits}f} {unit}", pos="below", gap=0)
