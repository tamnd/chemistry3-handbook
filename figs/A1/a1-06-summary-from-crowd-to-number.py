"""A1, Chapter 6, fig:act-summary. From the crowd to the corrected number of the opening, in four steps."""

from _a1_01 import places
from _a1_06 import PKA, STRUT, W, davies, ion, meter, page, panel, step

from chb.figlib import FULL, figure

K, I = round(PKA["phosphoric acid"][1], 2), 0.104
assert f"{K:.2f} {step(I):.3f} {K - 3 * step(I):.2f}" == "7.20 0.108 6.88"


@figure("a1-06-summary-from-crowd-to-number", size=(FULL, 2.1), aspect="auto", kind="map",
        alt="Four fields joined by arrows. A crowd of ions. The ionic strength, 0.104 mol/L. The step, 0.108, with the activity coefficient 0.78 for one charge. The meter: 7.20 minus 3 times 0.108 is 6.88.")
def way(c):
    page(c, FULL, 2.1)
    wide = 2.95
    for k, head in enumerate(("1. the crowd", "2. how crowded", "3. how much less", "4. the number")):
        x0 = 0.1 + 3.44 * k
        panel(c, x0, 0.9, x0 + wide, 4.35, "muted")
        c.text((x0 + wide / 2, 4.8), STRUT + head)
        if k:
            c.arrow((x0 - 0.45, 2.6), (x0 - 0.05, 2.6), color="ink", width=1.3)
    for j, (x, y) in enumerate(places(17, lambda x, y: True, (0.38, 1.18, 2.78, 4.08), 0.52, 3)):
        ion(c, x, y, 1 if j % 2 else -1, 0.19, width=0.8)
    m = 3.54 + wide / 2
    c.text((m, 3.2), r"$I = \frac{1}{2} \sum c_i z_i^2$")
    c.text((m, 1.9), r"$I = 0.104$ mol/L")
    m = 6.98 + wide / 2
    c.text((m, 3.45), r"$\gamma = 10^{-s z^2}$")
    c.text((m, 2.6), r"$s = 0.108$")
    c.text((m, 1.75), rf"$\gamma = {davies(1, I):.2f},\ {davies(2, I):.2f}$")
    m = 10.42 + wide / 2
    c.text((m, 3.55), r"$7.20 - 3 \times 0.108$")
    meter(c, m, 2.2, "pH 6.88")
    c.text((W / 2, 0.35), STRUT + "from three squares and one sum to the reading of the meter", color="mutedtext")
