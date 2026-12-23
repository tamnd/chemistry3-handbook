"""A1, Chapter 7, fig:edt-three-units. The hardness of a water in three units, with the two villages and four rivers."""

from _a1_07 import ANALYTE, GREY, STRUT, TITRANT, page, rivers

from chb.figlib import FULL, figure

X0, STEP = 3.55, 2.35                                        # the place of zero, and the centimetres for 1 mmol/L
CACO3, CAO = 100.09, 56.08 / 10                              # mg/L of calcium carbonate, German degrees, for 1 mmol/L
VILLAGES = (("the upper village", 0.30), ("the lower village", 2.50))
ROWS = {r["river"]: r["hard"] for r in rivers()}
NAMES = (("Amazon", "Amazon"), ("Danube", "Danube"), ("Volga", "Volga"), ("Colorado", "Colorado"))
assert [f"{ROWS[k]:.2f}" for k, _ in NAMES] == ["0.16", "1.50", "2.92", "3.42"]
assert [f"{2.5 * CACO3:.0f}", f"{2.5 * CAO:.1f}", f"{0.3 * CACO3:.0f}", f"{0.3 * CAO:.1f}"] == ["250", "14.0", "30", "1.7"]


@figure("a1-07-hardness-in-three-units", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three parallel scales from soft to hard: millimoles per litre from 0 to 4, milligrams of calcium carbonate per litre from 0 to 400, and German degrees from 0 to 22. "
            "The upper village stands at 0.30, 30 and 1.7, the lower one at 2.50, 250 and 14.0. The Amazon is at 0.16, the Danube at 1.50, the Volga at 2.92 and the Colorado at 3.42 mmol/L.")
def units(c):
    page(c, FULL, 2.3)
    rows = ((3.55, "mmol/L", 1.0, range(0, 5), 0.5), (2.35, "mg/L of CaCO₃".replace("₃", "$_3$"), CACO3, range(0, 401, 100), 50), (1.15, "German degrees", CAO, range(0, 21, 5), 1))
    c.polygon([(X0, 1.15), (X0 + 4.1 * STEP, 1.15), (X0 + 4.1 * STEP, 3.55), (X0, 3.55)], fill="#F3F6FA", color=None)
    for y, name, per, ticks, small in rows:
        c.arrow((X0, y), (X0 + 4.15 * STEP, y), width=1.1)
        c.text((X0 - 0.35, y), STRUT + name, pos="left", color="mutedtext")
        k = 0
        while k * small / per <= 4.05:
            x = X0 + k * small / per * STEP
            c.segment((x, y - 0.06), (x, y + 0.06), width=0.7)
            k += 1
        for t in ticks:
            x = X0 + t / per * STEP
            c.segment((x, y - 0.12), (x, y + 0.12), width=1.1)
            c.text((x, y - 0.38), str(t))
    for name, h in VILLAGES:
        x = X0 + h * STEP
        c.segment((x, 1.15), (x, 3.95), color=TITRANT, width=2.0)
        c.text((x + (0.45 if h < 1 else 0), 5.35), STRUT + name, color=TITRANT)
        c.segment((x, 3.95), (x, 5.05), color=TITRANT, width=1.0)
    for k, name in NAMES:
        x = X0 + ROWS[k] * STEP
        c.circle((x, 3.55), 0.1, n=20, fill=ANALYTE, color="white", width=0.7)
        c.text((x + (0.0 if k != "Amazon" else -0.35), 4.2), STRUT + name, color=ANALYTE)
    c.text((X0 + 0.05, 0.2), STRUT + "soft", color=GREY)
    c.text((X0 + 4.0 * STEP, 0.2), STRUT + "hard", color=GREY)
    c.arrow((X0 + 0.6, 0.2), (X0 + 3.7 * STEP, 0.2), color=GREY, width=0.8)
