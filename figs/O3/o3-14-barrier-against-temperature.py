"""O3, Chapter 14: barrier against temperature."""

from _o3_14 import limit
from _o3_14_draw import FULL, page, A, axes, B, measured, np, words, figure


@figure("o3-14-barrier-against-temperature", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The largest pass in kJ/mol against the temperature in kelvin, from 0 to 160 K. Two curves, for a gap of 2,500 Hz "
            "and for 25,000 Hz, lie close together and rise nearly in a straight line. Points stand on the upper one at 5 K "
            "with 0.70 kJ/mol and at 114 K with 19 kJ/mol.")
def barrier_against_temperature(c):
    page(c, FULL, 3.0)
    at = axes(c, (1.3, 10.6, 1.35, 6.8), (0, 160), (0, 30), [0, 40, 80, 120, 160], [0, 10, 20, 30], "temperature in K", "largest pass in kJ/mol")
    t = np.linspace(2, 160, 159)
    for gap, ink, dash, up in ((2500.0, A, "solid", 0.12), (25000.0, B, "dashed", -0.12)):
        c.path([at(a, float(limit(a, gap))) for a in t], color=ink, width=1.7, dash=dash)
        words(c, 10.7, at(160, float(limit(160.0, gap)))[1] + up, f"{gap:,.0f} Hz", ink, "right")
    for a, say in ((5.0, "5 K: 0.70"), (114.0, "−159 °C: 19")):
        p = at(a, float(limit(a)))
        measured(c, *p, r=0.1)
        words(c, *((p[0] + 0.35, p[1] + 1.45) if a < 50 else (p[0] - 0.15, p[1] + 0.4)), say, pos="right" if a < 50 else "left")
        if a < 50:
            c.segment((p[0] + 0.06, p[1] + 0.12), (p[0] + 0.6, p[1] + 1.25), color="muted", width=0.6)
