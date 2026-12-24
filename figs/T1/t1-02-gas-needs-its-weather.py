"""T1, Chapter 2, Section 2. The same twelve molecules at three kinds of weather. The heights follow from V = nRT/p."""

from _t1 import page, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.6
R = 0.08314462618                        # L bar / (mol K)
CASES = (("cold", 273.15, 1.0), ("hot", 373.15, 1.0), ("cold and pressed", 273.15, 2.0))
VM = [R * t / p for _, t, p in CASES]
assert [f"{v:.1f}" for v in VM] == ["22.7", "31.0", "11.4"]


@figure("t1-02-gas-needs-its-weather", size=(FULL, H), kind="particles",
        alt="Three cylinders with a piston, each with twelve molecules of nitrogen. At 0 degrees Celsius and 1 bar the gas has the height for 22.7 litres in each mole. At 100 degrees and 1 bar it is higher, 31.0 litres. At 0 degrees and 2 bar it is half as high, 11.4 litres.")
def way(c):
    page(c, FULL, H)
    for k, ((name, t, p), v) in enumerate(zip(CASES, VM, strict=True)):
        x = 0.75 + 4.3 * k
        box = pt.piston(c, x, 1.75, x + 3.4, 5.75, 1.75 + 3.5 * v / VM[1])
        pt.fill(c, box, {"N2": 12}, r=0.15, seed=4 + k, gap=0.03)
        words(c, x + 1.7, 6.2, name)
        words(c, x + 1.7, 1.35, f"{t - 273.15:.0f} °C, {p:.0f} bar")
        words(c, x + 1.7, 0.85, f"{v:.1f} L for each mole")
    pt.not_to_scale(c, (6.73, 0.25))
