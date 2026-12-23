"""S13, Chapter 3, fig:zed-ion-symbols. Four ions with the sum that gives the charge."""

from _s13 import ELECTRON, PROTON, electron, page, proton

from chb.figlib import FULL, figure


@figure("s13-03-ion-symbols", size=(FULL, 1.5), kind="map",
        alt=("Four cards. Na plus: 11 protons, 10 electrons. Mg 2 plus: 12 protons, 10 electrons. Cl minus: 17 protons, 18 "
             "electrons. O 2 minus: 8 protons, 10 electrons. Under each stands the sum: plus 1, plus 2, minus 1, minus 2."))
def ions(c):
    page(c, FULL, 1.5)
    for k, (s, p, e) in enumerate((("Na^+", 11, 10), ("Mg^{2+}", 12, 10), ("Cl^-", 17, 18), ("O^{2-}", 8, 10))):
        x, q = 0.25 + 3.28 * k, p - e
        colour = PROTON if q > 0 else ELECTRON
        c.rounded_rect(x, 0.2, x + 3.1, 3.6, 0.12, color=colour, width=0.9)
        c.label((x + 1.55, 2.95), rf"\mathrm{{{s}}}", pos="center", size="Large")
        proton(c, x + 0.4, 2.05, 0.16)
        c.text((x + 0.7, 2.05), f"{p} protons", pos="right", gap=0, size="footnotesize")
        electron(c, x + 0.4, 1.45, 0.14)
        c.text((x + 0.7, 1.45), f"{e} electrons", pos="right", gap=0, size="footnotesize")
        c.text((x + 1.55, 0.65), f"{p} − {e} = {'+' if q > 0 else '−'}{abs(q)}", pos="center")
