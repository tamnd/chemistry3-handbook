"""P1, Chapter 8, fig:pul-ions-same-electrons. Four ions with ten electrons each, to scale."""

from _p1_08 import CLOUD, ION, LEFT, PUSH, slater

from chb.figlib import FULL, figure, tint

IONS = (("O", 8, r"\mathrm{O}^{2-}"), ("F", 9, r"\mathrm{F}^{-}"), ("Na", 11, r"\mathrm{Na}^{+}"), ("Mg", 12, r"\mathrm{Mg}^{2+}"))
assert [f"{slater(z, 10)[2]:.2f}" for _, z, _ in IONS] == ["3.85", "4.85", "6.85", "7.85"]


@figure("p1-08-ions-same-electrons", size=(FULL, 2.5), kind="particles",
        alt="Four ions with ten electrons each, as discs to one scale. The oxide ion with 8 protons has the radius 140 "
            "picometres, the fluoride ion with 9 protons 133, the sodium ion with 11 protons 99, and the magnesium ion with "
            "12 protons 71. The more protons, the smaller the disc.")
def same(c):
    k = 1 / 105
    x = 0.0
    for s, z, name in IONS:
        r = ION[s] * k
        c.circle((x, 0), r, fill=tint(CLOUD, 0.6), color="ink", width=0.7)
        c.circle((x, 0), 0.34, fill=PUSH, color="none", width=0)
        c.label((x, 0), f"{z}+", pos="center", color="white", size="footnotesize", tick=True)
        c.label((x, 1.62), name, pos="center")
        c.label((x, -1.68), rf"{ION[s]:.0f}\ \mathrm{{pm}}", pos="center")
        c.label((x, -2.25), rf"Z_\mathrm{{eff}} = {slater(z, 10)[2]:.2f}", pos="center", color=LEFT)
        x += 3.2
