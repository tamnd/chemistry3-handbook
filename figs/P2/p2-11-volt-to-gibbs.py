"""P2, Chapter 11, fig:ele-volt-to-gibbs. Three scales for one fact: E, the Gibbs energy and log K, for z = 2."""

import math

from _p2_11_table import E0, RT, F

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

Z = 2
CASES = ((-E0["Cu"], ("Cu", "H+")), (E0["Ag"] - E0["Cu"], ("Cu", "Ag+")), (E0["Cu"] - E0["Zn"], ("Zn", "Cu^2+")))


@figure("p2-11-volt-to-gibbs", size=(FULL, 2.7), kind="graph",
        alt="Three horizontal scales, one under the other, for two electrons: the standard voltage from minus 0.4 to "
            "1.2 volts, the standard Gibbs energy from plus 77 to minus 232 kilojoules per mole, and the logarithm of "
            "K from minus 14 to 41. Three vertical lines cross them. Copper with acid: minus 0.34 volt, plus 65.5, minus "
            "11.5. Copper with silver ions: 0.46 volt, minus 88.7, 15.5. Zinc with copper ions: 1.10 volts, minus "
            "212.5, 37.2.")
def volt_to_gibbs(c):
    k = 9.0
    g = Z * F / 1000                                                         # kJ/mol for one volt
    lk = Z * F / (RT * math.log(10))                                         # powers of ten for one volt
    rows = ((3.6, "$E^\\circ$ in V", 1.0, [-0.4 + 0.2 * i for i in range(9)], "{:.1f}"),
            (1.8, "$\\Delta G^\\circ$ in kJ/mol", -1 / g, [50 - 50 * i for i in range(6)], "{:.0f}"),
            (0.0, "$\\log K$", 1 / lk, list(range(-10, 41, 10)), "{:.0f}"))
    for y, name, scale, ticks, form in rows:
        c.segment((-0.42 * k, y), (1.24 * k, y), width=1.1)
        for t in ticks:
            x = k * scale * t
            c.segment((x, y - 0.12), (x, y + 0.12), width=1.0)
            if any(abs(x - k * e) < 0.45 for e, _ in CASES):                 # the line of a case runs through the number
                x += 0.42 if any(0 <= x - k * e < 0.45 for e, _ in CASES) else -0.42
            c.text((x, y - 0.38), "0" if abs(t) < 1e-9 else form.format(t).replace("-", "−"), size="footnotesize")
        c.text((-0.45 * k, y), name, pos="left", gap=0)
    for y in (0, 1.8, 3.6):
        c.segment((0, y + 0.12), (0, y + 1.3 if y < 3 else y + 0.6), width=0.6, color="muted", dash="dashed")
    for e, (a, b) in CASES:
        c.segment((k * e, 0), (k * e, 4.2), width=1.2)
        for y in (0, 1.8, 3.6):
            c.circle((k * e, y), 0.09, width=0.5, fill="ink")
        c.label((k * e, 4.5), ch.tex(a) + r"\text{ with }" + ch.tex(b), pos="center",
                size="footnotesize")
    c.text((-0.2 * k, -1.1), "stays as it is", size="footnotesize")
    c.text((0.6 * k, -1.1), "runs to the end", size="footnotesize")
