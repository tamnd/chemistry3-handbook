"""P2, Chapter 12, fig:cor-aluminium-energy. Where the 4.6 volts of a cell go, after the report of 2007."""

from _p2_12_metal import PARTS, Q_AL, kwh

from chb.figlib import BACK, FULL, figure, tint

COLOUR = (("#2F6DB5", 0.45), ("#C2571A", 0.45), ("#C2571A", 0.6), ("#C2571A", 0.72), ("#C2571A", 0.85))
# in a real cell 95 of 100 electrons make metal that stays (doe2007): kg in a day, kWh for 1 kg, a can of 14 g
assert round(0.95 * 500e3 * 86400 / Q_AL, -1) == 3830 and round(kwh(4.60) / 0.95, 1) == 14.4
assert round(0.014 * 14.4, 2) == 0.20


@figure("p2-12-aluminium-energy", size=(FULL, 2.0), kind="graph",
        alt="One long bar for the 4.6 volts of an aluminium cell, cut into five pieces: reaction 1.20, getting across the "
            "surfaces 0.60, bath 1.75, carbon above and below 0.75, and wires 0.30. A second scale gives the energy for "
            "one kilogram, 13.7 kilowatt hours in all, of which the reaction takes 3.6.")
def bar(c):
    s = 2.6
    x = 0
    for (name, v), (col, k) in zip(PARTS, COLOUR, strict=True):
        c.path([(x * s, 0), ((x + v) * s, 0), ((x + v) * s, 1), (x * s, 1)], closed=True, width=0.7, fill=tint(col, k), layer=BACK)
        mid = (x + v / 2) * s
        c.text((mid, 0.5), f"{v:.2f}" + (" V" if v > 1 else ""), size="footnotesize")
        for i, part in enumerate(reversed(name.split("\n"))):
            c.text((mid + (0.15 if name == "wires" else 0), 1.3 + 0.38 * i), part, size="footnotesize")
        x += v
    c.arrow((0, -0.35), (5.0 * s, -0.35), width=0.8)
    for v in range(5):
        c.segment((v * s, -0.35), (v * s, -0.45), width=0.8)
        c.text((v * s, -0.72), str(v), size="footnotesize")
    c.text((5.05 * s, -0.35), "volts", pos="right", gap=0, size="footnotesize")
    c.arrow((0, -1.35), (5.0 * s, -1.35), width=0.8)
    for e in (0, 3, 6, 9, 12):
        p = e / kwh(1.0) * s
        c.segment((p, -1.35), (p, -1.45), width=0.8)
        c.text((p, -1.72), str(e), size="footnotesize")
    c.text((5.05 * s, -1.35), "kWh for 1 kg", pos="right", gap=0, size="footnotesize")
