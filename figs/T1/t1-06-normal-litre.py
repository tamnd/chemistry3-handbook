"""T1, Chapter 6, Section 1. One mole of a gas in the three kinds of weather that are called normal."""

from _t1 import page
from _t1_06 import AIR, rect, tint, words

from chb.figlib import BACK, FILL, FULL, figure

H = 2.85
R = 0.08314462618                             # L bar / (mol K)
CASES = (("chemists", 0, 1.0, "1.000 bar"), ("many tables", 0, 1.01325, "1.013 bar"), ("natural gas", 15, 1.01325, "1.013 bar"))
VM = [R * (t + 273.15) / p for _, t, p, _ in CASES]
assert [f"{v:.2f}" for v in VM] == ["22.71", "22.41", "23.64"]


@figure("t1-06-normal-litre", size=(FULL, H), kind="graph",
        alt="Three boxes with one mole of a gas. The box of the chemists, at 0 degrees Celsius and 1.000 bar, has 22.71 litres. The box of many tables, at 0 degrees and 1.013 bar, has 22.41 litres. The box for natural gas, at 15 degrees and 1.013 bar, has 23.64 litres. The upper part of each picture is enlarged so that the difference can be seen.")
def way(c):
    page(c, FULL, H)
    at = lambda v: 1.9 + (v - 21.5) * 1.35
    for k, ((who, t, _, p), v) in enumerate(zip(CASES, VM, strict=True)):
        x = 1.65 + 4.1 * k
        rect(c, x, 1.9, x + 2.9, at(v), width=1.2, fill=tint(AIR, 0.82), layer=FILL)
        words(c, x + 1.45, (1.9 + at(v)) / 2, f"{v:.2f} L", line=0.4)
        words(c, x + 1.45, 6.1, who)
        words(c, x + 1.45, 5.62, f"{t} °C, {p}")
        c.path([(x - 0.12, 2.05), (x + 0.1, 2.15), (x - 0.1, 2.25), (x + 0.12, 2.35)], color="white", width=3.0)
        c.path([(x - 0.12, 2.05), (x + 0.1, 2.15), (x - 0.1, 2.25), (x + 0.12, 2.35)], width=0.9)
    for v in (22, 23, 24):
        c.segment((1.3, at(v)), (13.2, at(v)), color="light", width=0.6, layer=BACK)
        words(c, 1.25, at(v), f"{v} L", pos="left", colour="mutedtext")
    words(c, 7.2, 7.0, "one mole, and it is called normal in each")
    words(c, 7.2, 1.15, "the boxes begin at 21.5 L, so the differences look too large", colour="mutedtext")
