"""S13, Chapter 9, fig:mos-inside-not-outside. Ten metals from outside and from inside: the price of the first electron, and the
energy of the X-ray packet, 1240 divided by the wavelength."""

import csv

from _s13_09 import AMBER, ROOT, STRONG, SYMBOL, TEAL, TEN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open(ROOT / "data/P1/moore-1958/extract/table-34.csv", encoding="utf-8", newline="") as f:
    PRICE = {int(r["Z"]): float(r["I"]) for r in csv.DictReader(f) if r["I"]}


@figure("s13-09-inside-not-outside", size=(FULL, 2.6), panels=2, share=False, aspect="auto", kind="graph",
        alt="Two graphs over the places 20 to 30. On the left, the price of the first electron: it goes from 6 to 9 electronvolts up and down, with no rule for the eye. On the right, the energy of the X-ray packet: it goes up at each step, from 3680 to 8580 electronvolts.")
def graphs(outside, inside):
    ph.plot_frame(outside, 19, 31, 0, 11, "Z", r"\text{price}", "", "eV", xticks=range(20, 31, 2), yticks=(0, 2, 4, 6, 8, 10))
    outside.path([(z, PRICE[z]) for z in range(20, 31)], color=AMBER, width=1.2)
    for z in range(20, 31):
        outside.point((z, PRICE[z]), color=AMBER, r=2.0)
    outside.caption = "outside: the first electron"
    ph.plot_frame(inside, 19, 31, 0, 11000, "Z", r"\text{packet}", "", "eV", xticks=range(20, 31, 2), yticks=range(0, 10001, 2000),
                  yticklabels=("0", "2000", "4000", "6000", "8000", r"10{,}000"))
    inside.path([(z, 1240 / STRONG[z]) for z in TEN], color=TEAL, width=1.2)
    for z in TEN:
        inside.point((z, 1240 / STRONG[z]), color=TEAL, r=2.0)
    inside.caption = "inside: the X-ray"
    for c, v, e, side in ((outside, 29, PRICE[29], "below"), (inside, 29, 1240 / STRONG[29], "above")):
        c.label((v, e), rf"\mathrm{{{SYMBOL[v]}}}", pos=side, size="footnotesize", gap=5)
