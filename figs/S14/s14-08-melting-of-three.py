"""S14, Chapter 8, fig:met-melting-of-three. The melting points of sodium, magnesium and aluminium as bars."""

from _s14_08 import METALLIC, STRUT, metals, page, tint

from chb.figlib import figure
from chb.figlib import physics as ph

SIZE = (4.75, 2.65)


@figure("s14-08-melting-of-three", size=SIZE, kind="graph",
        alt="Three bars for melting points in degrees C. Sodium with one electron for each core has 98, magnesium with two has 650, and aluminium with three has 660. "
            "The first step is high and the second is tiny.")
def melting_of_three(c):
    page(c, *SIZE)
    f = ph.Frame(c, (0, 3), (0, 800), box=(1.3, 1.45, 11.3, 5.9))
    f.axes("", "", xticks=(), yticks=(0, 200, 400, 600, 800), over=(0.2, 0.25))
    c.text((1.5, 6.35), STRUT + "melting point, in °C", pos="right", gap=0)
    rows = {r["symbol"]: r for r in metals()}
    for k, (s, name) in enumerate((("Na", "sodium"), ("Mg", "magnesium"), ("Al", "aluminium"))):
        t = float(rows[s]["melting_K"]) - 273.15
        c.polygon([f(k + 0.22, 0), f(k + 0.78, 0), f(k + 0.78, t), f(k + 0.22, t)], fill=tint(METALLIC, 0.45), color=METALLIC, width=1.0)
        c.label(f(k + 0.5, t), f"{t:.0f}", pos="above")
        c.text((f(k + 0.5, 0)[0], 1.02), STRUT + name)
        c.text((f(k + 0.5, 0)[0], 0.42), STRUT + (f"{k + 1} electron" if k == 0 else f"{k + 1} electrons"))
