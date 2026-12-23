"""S13, Chapter 9, fig:mos-isotopes-explain-the-swap. The isotopes of tellurium and of iodine on one scale of mass numbers.
Shares: IAEA, Live Chart of Nuclides."""

from _s13 import page
from _s13_09 import AMBER, MASS, PRINTED, TEAL
from _s13_lines import Scale

from chb.figlib import FULL, figure

TELLURIUM = {120: 0.09, 122: 2.55, 123: 0.89, 124: 4.74, 125: 7.07, 126: 18.84, 128: 31.74, 130: 34.08}
assert abs(sum(TELLURIUM.values()) - 100) < 0.01


@figure("s13-09-isotopes-explain-the-swap", size=(FULL, 3.1), kind="graph",
        alt="Two bar graphs on one scale of mass numbers from 119 to 131. Tellurium, 52 protons, has bars at 120, 122, 123, 124, 125, 126, 128 and 130; the largest are 128 with 32 and 130 with 34 of 100 atoms, and its mean is at 127.60. "
            "Iodine, 53 protons, has one bar at 127 with 100 of 100 atoms, and its mean is at 126.90.")
def bars(c):
    page(c, FULL, 3.1)
    x0, x1 = 3.3, 2.54 * FULL - 0.5
    for y0, y1, isotopes, s, colour, full, words in ((4.75, 7.0, TELLURIUM, "Te", TEAL, 42, ("tellurium", "52 protons")), (1.35, 3.3, {127: 100.0}, "I", AMBER, 118, ("iodine", "53 protons"))):
        scale = Scale(c, (x0, y0, x1, y1), 118.5, 131.5)
        scale.axis(range(119, 132), "mass number" if s == "I" else "")
        for a, share in isotopes.items():
            scale.bar(a, share, 0.42, full, "" if share < 0.5 or s == "I" else f"{share:.0f}", colour)
        c.segment((scale(MASS[s]), y0), (scale(MASS[s]), y1 + 0.02), color="ink", width=1.0, dash="dashed")
        c.label((scale(MASS[s]), y1), rf"\text{{mean }}{PRINTED[s]}", pos="above right" if s == "Te" else "above left", size="footnotesize", gap=1)
        if s == "I":
            c.text((scale(127.35), y0 + 0.8), "100 of 100 atoms", pos="right")
        c.text((0.1, (y0 + y1) / 2 + 0.25), words[0], pos="right", color=colour)
        c.text((0.1, (y0 + y1) / 2 - 0.25), words[1], pos="right")
