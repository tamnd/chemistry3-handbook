"""P3, Chapter 8, fig:fug-map. Lines of one temperature of carbon dioxide with the dome."""

from _p3_08 import CRITICAL, DOME, LIQUID, WARM, dot, grey, line, note, page, physics, pvt, tint, words

from chb.figlib import FULL, figure

TEMPS = ((286.25, "13.1 °C"), (294.65, "21.5 °C"), (304.25, "31.1 °C"), (308.65, "35.5 °C"), (321.25, "48.1 °C"))


@figure("p3-08-map-of-carbon-dioxide", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Pressure against molar volume of carbon dioxide. A dome stands on the lower left with its top at 0.094 L and 73.8 bar. Lines at 13.1 and 21.5 degrees cross it "
            "as flat pieces at 48.6 and 59.3 bar. The line at 31.1 degrees passes the top, and those at 35.5 and 48.1 degrees run above it.")
def chart(c):
    page(c, FULL, 3.6)
    f = physics.Frame(c, (0, 0.4), (30, 115), box=(1.1, 1.1, 11.3, 8.4))
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2, 0.3, 0.4), yticks=(40, 60, 80, 100))
    tc, pc, vc, _ = CRITICAL["CO2"]
    low = [r for r in DOME if r[1] >= 30]
    left, right = [(r[2], r[1]) for r in low], [(r[3], r[1]) for r in low if r[3] <= 0.4]
    c.path([tuple(f(*q)) for q in [(left[0][0], 30), *left, *right[::-1]] + [(0.4, 30)]], closed=True, fill=tint(LIQUID, 0.55), color=None)
    line(c, f, left + right[::-1], "ink", 1.0, "dashed")
    for (T, name), col in zip(TEMPS, WARM, strict=True):
        for k, piece in enumerate(pvt(T)):
            line(c, f, piece, col, 1.7)
            if k == 1:
                for q in piece:
                    dot(c, f(*q), col, 0.06)
    at = (0.4, 0)
    for (T, name), col, y in zip(TEMPS, WARM, (40.3, 44.1, 47.6, 51.0, 56.4), strict=True):
        words(c, f(*at)[0] + 0.12, f(0, y)[1], name, col, pos="right")
    note(c, tuple(f(vc, pc)), (5.3, 7.0), "critical point", "right")
    words(c, *f(0.142, 41), "liquid and gas", "ink")
    note(c, tuple(f(0.35, 43.8)), tuple(f(0.33, 70)), "gas", "above")
    c.text(tuple(f(0.018, 48)), "liquid", pos="center")
    grey(c, 0.1, 8.85, "pressure in bar", pos="right")
    words(c, 6.2, 0.35, "volume of one mole in L")
