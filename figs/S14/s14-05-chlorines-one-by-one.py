"""S14, Chapter 5, fig:une-chlorines-one-by-one. The measured dipole moments from methane to tetrachloromethane."""

from _s14_05 import DIPOLE, MARK, ph, words
from chb.figlib import WIDE, figure, tint

FIVE = ["CH4", "CH3Cl", "CH2Cl2", "CHCl3", "CCl4"]
NAMES = [r"\mathrm{CH_4}", r"\mathrm{CH_3Cl}", r"\mathrm{CH_2Cl_2}", r"\mathrm{CHCl_3}", r"\mathrm{CCl_4}"]
assert [DIPOLE[s] for s in FIVE] == [0, 1.87, 1.60, 1.01, 0]


@figure("s14-05-chlorines-one-by-one", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A graph with five bars for the dipole moment in debye. Methane has 0, chloromethane 1.87, dichloromethane 1.60, trichloromethane 1.01 and "
            "tetrachloromethane 0.")
def bars(c):
    f = ph.Frame(c, (0, 5), (0, 2), box=(0, 0, 9.0, 4.4))
    f.axes("", "", xticks=(), yticks=(0, 0.5, 1, 1.5, 2))
    for k, (s, name) in enumerate(zip(FIVE, NAMES, strict=True)):
        a, b = f(k + 0.24, 0), f(k + 0.76, DIPOLE[s])
        if DIPOLE[s]:
            c.path([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], closed=True, fill=tint(MARK, 0.55), color=MARK, width=0.8)
        c.label(f(k + 0.5, DIPOLE[s]), f"{DIPOLE[s]:g}" if not DIPOLE[s] else f"{DIPOLE[s]:.2f}", pos="above", size="footnotesize")
        c.label(f(k + 0.5, 0), name, pos="below", gap=4, size="footnotesize")
    words(c, (0.15, 4.75), "dipole moment in debye", size="footnotesize", pos="right")
