"""F1, Chapter 4, fig:slo-sum-rule. The air of Mauna Loa as a straight line plus a season: the slopes add."""

from _f1_04 import AIR, CO2, OTHER, SLOPE, THIRD, YEAR, air

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TREND = 2.8                                            # ppm/yr, the mean of the gains +3.04 and +2.51
A, B = air(2025, 5), air(2025, 9)
RUN = 123 / 365                                        # yr
TOTAL = (B[1] - A[1]) / RUN
SEASON = (B[1] - A[1] - TREND * RUN) / RUN
assert round((3.04 + 2.51) / 2, 1) == TREND and round(TOTAL, 1) == -16.5 and round(SEASON, 1) == -19.3
KEEP = (YEAR > 2024.0) & (YEAR < 2026.0)
MID = float(YEAR[KEEP].mean())
LEVEL = float(CO2[KEEP].mean())


def line(t):
    return LEVEL + TREND * (t - MID)


@figure("f1-04-sum-rule", size=(FULL, 2.4), kind="graph",
        alt="Three graphs over the years 2024 and 2025. The first is a straight line that rises by 2.8 ppm per year. The "
            "second is a wave of the seasons that falls from May to September 2025 at 19.3 ppm per year. The third is the "
            "measured curve, the sum of the two, and it falls in the same months at 16.5 ppm per year.")
def sum_rule(c):
    ts = YEAR[KEEP]
    parts = ((line, (420, 432), "(a) the trend", f"+{TREND}", OTHER),
             (lambda t: 0, (-6, 6), "(b) the season", f"{SEASON:.1f}", THIRD),
             (None, (420, 432), "(c) the sum", f"{TOTAL:.1f}", SLOPE))
    full = dict(zip(ts, CO2[KEEP], strict=True))
    for i, (_, yr, words, number, colour) in enumerate(parts):
        f = ph.Frame(c, (2024, 2026), yr, box=(7.5 * i, 0, 7.5 * i + 5.9, 6.0))
        f.axes("", "", "", "", xticks=(2024, 2025, 2026), yticks=(420, 424, 428, 432) if i != 1 else (-6, -3, 0, 3, 6), over=0.4)
        value = {0: line, 1: lambda t: full[t] - line(t), 2: lambda t: full[t]}[i]
        c.curve([f(t, value(t)) for t in ts], color=AIR, width=1.2 if i == 0 else 0.9)
        if i:
            c.points([f(t, value(t)) for t in ts], color=AIR, r=1.2)
        a, b = (min(ts, key=lambda t, p=p: abs(t - p[0])) for p in (A, B))
        c.segment(f(a, value(a)), f(b, value(b)), color=colour, width=2.0)
        c.points([f(a, value(a)), f(b, value(b))], color=colour, r=2.2)
        c.text((0.1 + 7.5 * i, 6.75), words + (" (ppm)"), pos="right", gap=0)
        c.label((7.5 * i + 5.9, 0.75), number, pos="left", color=colour, gap=2)
    c.text((0, -1.75), "the numbers in colour: the slope from May to September 2025, in ppm per year", pos="right", gap=0)
