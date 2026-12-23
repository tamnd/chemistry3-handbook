"""P4, Chapter 8, fig:pas-height-to-time. A ruler at 25 °C: heights above, mean waits below."""

from _p4_08 import FORMED, FULL, INK, PASS, SMALL, UNDER, height, page, text, tint

from chb.figlib import figure

H = 1.75
YEAR = 365.25 * 86400
TIMES = ((1e-9, "1 ns"), (1e-6, "1 µs"), (1e-3, "1 ms"), (1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (YEAR, "1 year"), (100 * YEAR, "100 years"), (4.54e9 * YEAR, "age of the Earth"))
G = [round(height(1 / t, 298.15), 1) for t, _ in TIMES]
assert G == [21.7, 38.8, 55.9, 73.0, 83.2, 93.3, 101.2, 115.8, 127.2, 171.0]
X0, X1 = 0.45, 12.9


def x(g):
    return X0 + (X1 - X0) * g / 180


@figure("p4-08-height-to-time", size=(FULL, H), kind="graph",
        alt="A ruler for 25 degrees Celsius. Above, the height from 0 to 180 kilojoules per mole. Below, the mean wait: 1 nanosecond at 21.7, 1 microsecond at 38.8, 1 millisecond at 55.9, "
            "1 second at 73.0, 1 hour at 93.3, 1 day at 101.2, 1 year at 115.8, 100 years at 127.2, and the age of the Earth at 171.0.")
def ruler(c):
    page(c, FULL, H)
    c.rounded_rect(X0 - 0.25, 1.95, X1 + 0.3, 2.65, 0.08, color=INK, fill=tint(FORMED, 0.88), width=0.8, layer=UNDER)
    for g in range(0, 181, 5):
        c.segment((x(g), 2.65), (x(g), 2.35 if g % 20 == 0 else 2.5), color=INK, width=0.7)
        if g % 20 == 0:
            c.text((x(g), 2.65), str(g), pos="above", gap=3, size=SMALL)
    text(c, 6.7, 3.75, r"height $\Delta G^\ddagger$ in kJ/mol at 25\,°C", PASS)
    up = {"1 min": 1, "1 day": 1, "100 years": 1}
    for g, (_, name) in zip(G, TIMES, strict=True):
        low = up.get(name, 0)
        c.segment((x(g), 1.95), (x(g), 1.05 if low else 1.7), color=INK, width=0.7)
        c.text((x(g), 1.05 if low else 1.7), name, pos="below", gap=2, size=SMALL)
    text(c, 1.75, 0.4, "mean wait $1/k$", PASS)
