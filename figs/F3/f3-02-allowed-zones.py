"""F3, Chapter 2, fig:usi-allowed-zones. For six kinds of result the zone that is possible, and one slip outside of it."""

from _f3_02 import GOOD, POINT, tint

from chb.figlib import FULL, figure

# What was computed, the zone with its two ends in words, the slip in words, and the slip and the ends on a scale that
# is 1 at the upper end of the zone. All slips are made up, but 1.77 kg/L is the fuel of the sum in Montreal.
ROWS = [("mass fraction", "0", "1", "1.25", 1.25),
        ("yield of a dry product", "0", r"100\,\%", r"112\,\%", 1.12),
        ("something in water", "0", "55 mol/L", "80 mol/L", 80 / 55),
        ("liquid that floats on water", "0", "1 kg/L", "1.77 kg/L", 1.77)]
COLD, HOT, WRONG = 15, 70, 5                        # degrees: two waters, and an impossible end of their mixture


@figure("f3-02-allowed-zones", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Six lines, each with a thick zone of possible values and a red cross outside. A mass fraction lies from 0 to 1, "
            "and the cross is at 1.25. A yield lies below 100 percent, cross at 112. A concentration in water lies below "
            "55 moles per litre, cross at 80. A floating liquid is below 1 kilogram per litre, cross at 1.77. A mixture of "
            "water at 15 and 70 degrees ends between the two, cross at 5. A molar mass is above 1 gram per mole, cross "
            "at 0.018.")
def allowed_zones(c):
    c.view(0, 381.6, 0, 183.6)
    x0, one = 158, 100
    rows = [(n, (x0, a), (x0 + one, b), (x0 + one * s, w), False) for n, a, b, w, s in ROWS]
    k = one / (HOT - COLD)
    rows.append(("mixture of water, 15 and 70 °C", (x0 + 60, f"{COLD} °C"), (x0 + 60 + one, f"{HOT} °C"),
                 (x0 + 60 - k * (COLD - WRONG), f"{WRONG} °C"), False))
    rows.append(("molar mass of a compound", (x0 + 78, "1 g/mol"), (x0 + 196, ""), (x0 + 60, "0.018 g/mol"), True))
    for r, (name, (a, low), (b, high), (s, slip), open_end) in enumerate(rows):
        y = 163 - 28 * r
        c.text((2, y), name, pos="right", gap=0)
        lo, hi = min(a, s), max(b, s)
        c.segment((lo, y), (hi, y), color="muted", width=0.6)
        c.polygon([(a, y - 4), (b, y - 4), (b, y + 4), (a, y + 4)], fill=tint(GOOD, 0.45), color=GOOD, width=0.8)
        if open_end:
            c.arrow((b, y), (b + 16, y), color=GOOD, width=1.6)
        for p, words in ((a, low), (b, high)):
            c.text((p, y - 11), words, gap=0)
        for q in (-1, 1):
            c.segment((s - 3.6, y - 3.6 * q), (s + 3.6, y + 3.6 * q), color=POINT, width=1.5)
        side = 1 if s > b else -1
        c.text((s + 8 * side, y), slip, pos="right" if side > 0 else "left", gap=0, color=POINT)
