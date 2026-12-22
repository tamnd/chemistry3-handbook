"""P2, Chapter 3, fig:hea-dry-and-wet. Three salts, dry, as a crystal with water, and dissolved. Heights to scale."""

from _p2_03 import HEAT_IN, HEAT_OUT, dh, step

from chb.figlib import FULL, figure

UNIT = 21.0              # kJ/mol for one centimetre of the drawing
# the dry salt, the crystal with water, the molecules of water in it, the ions, and the words
SALTS = [("MgSO4(cr)", "MgSO4.7H2O(cr)", 7, {"Mg^2+(aq)": 1, "SO4^2-(aq)": 1}, "magnesium sulfate", r"\mathrm{MgSO_4\cdot 7\,H_2O}", r"\mathrm{MgSO_4 + 7\,H_2O}"),
         ("Na2CO3(cr)", "Na2CO3.10H2O(cr)", 10, {"Na+(aq)": 2, "CO3^2-(aq)": 1}, "sodium carbonate", r"\mathrm{Na_2CO_3\cdot 10\,H_2O}", r"\mathrm{Na_2CO_3 + 10\,H_2O}"),
         ("CuSO4(cr)", "CuSO4.5H2O(cr)", 5, {"Cu^2+(aq)": 1, "SO4^2-(aq)": 1}, "copper sulfate", r"\mathrm{CuSO_4\cdot 5\,H_2O}", r"\mathrm{CuSO_4 + 5\,H_2O}")]
WET = [dh({dry: 1, "H2O(l)": n}, {wet: 1}) for dry, wet, n, *_ in SALTS]
SOLVED = [dh({dry: 1}, ions) for dry, _, _, ions, *_ in SALTS]
assert [round(x, 2) for x in WET] == [-103.00, -92.34, -79.14]
assert [round(x, 2) for x in SOLVED] == [-91.22, -26.70, -73.14]


@figure("p2-03-dry-and-wet", size=(FULL, 3.0), kind="energy-profile",
        alt="Three ladders of enthalpy, to scale, in kilojoules for each mole. In each the dry salt with its water is on top at "
            "zero. For magnesium sulfate the crystal with 7 water molecules is at minus 103.0 and the solution at minus 91.2. "
            "For sodium carbonate the crystal with 10 is at minus 92.3 and the solution at minus 26.7. For copper sulfate the "
            "crystal with 5 is at minus 79.1 and the solution at minus 73.1.")
def dry_and_wet(c):
    for k, (_, _, _, _, name, crystal, dry) in enumerate(SALTS):
        x, w, s = 4.75 * k, WET[k] / UNIT, SOLVED[k] / UNIT
        c.text((x + 1.95, 1.05), name, pos="center")
        step(c, x, x + 3.9, 0, dry, size="footnotesize")
        step(c, x, x + 1.75, w)
        c.label((x + 0.95, w), crystal, pos="below", gap=3, size="footnotesize")
        step(c, x + 2.15, x + 3.9, s)
        c.text((x + 3.2, s), "in water", pos="below", gap=3, size="footnotesize")
        c.arrow((x + 3.0, 0), (x + 3.0, s), color=HEAT_OUT, width=1.5)
        c.label((x + 3.08, s / 2), f"{SOLVED[k]:.1f}", pos="right", color=HEAT_OUT, gap=1)
        c.helper((x + 1.75, w), (x + 2.6, w))
        c.arrow((x + 2.4, w), (x + 2.4, s), color=HEAT_IN, width=1.5)
        c.label((x + 2.3, (w + s) / 2 + 0.05), f"+{SOLVED[k] - WET[k]:.1f}", pos="left", color=HEAT_IN, gap=1)
