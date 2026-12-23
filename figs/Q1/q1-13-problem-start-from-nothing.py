"""Q1, Chapter 13, fig:scf-three-starts. The energy of four walks for HeH+."""
from _q1_13 import FULL, GAIN, HEH, KINETIC, ONE, TWO, dens, energy, frame, page, walk

from chb.figlib import figure

S = HEH["S"]


@figure("q1-13-problem-start-from-nothing", size=(FULL, 2.9), kind="graph",
        alt="Energies of the electrons for four walks against the rounds done, from 0 to 7. Three walks begin at minus 2.69, minus 4.05 and minus 2.24 and all lie at minus 4.23 from round 3 on. "
            "The fourth begins at minus 2.24 too, goes up to minus 1.87 in the first round and stays at minus 1.84.")
def walks(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 7), (-4.8, -1.5), (1.3, 1.35, 9.3, 6.6))
    f.axes("", "", xticks=range(8), yticks=(-4.5, -4, -3.5, -3, -2.5, -2, -1.5), over=0.2)
    c.text((5.3, 0.45), "rounds done")
    c.text((0.1, 7.05), "energy of the electrons, in $E_\\mathrm{h}$", pos="right", gap=0, color="muted")
    want = {"both at the hydrogen": (-2.6890, -4.2227, -4.2275), "equal parts": (-4.0482, -4.2273, -4.2275), "a minus sign": (-2.2436, -4.0058, -4.2233), "upper orbital each time": (-2.2436, -1.8666, -1.8459)}
    for (name, start, upper, colour) in (("both at the hydrogen", (0, 0, 2), False, TWO), ("equal parts", dens(1, 1, S), False, ONE), ("a minus sign", dens(1, -1, S), False, GAIN), ("upper orbital each time", dens(1, -1, S), True, KINETIC)):
        e = [energy(HEH, p) for p in walk(HEH, start, 8, upper=upper)]
        assert all(abs(a - b) < 6e-5 for a, b in zip(e, want[name], strict=False)), (name, e)
        c.path([f(i, v) for i, v in enumerate(e)], color=colour, width=1.5)
        for i, v in enumerate(e):
            f.point(i, v, color=colour, r=2.4)
    c.text(f(0.55, -3.12), "both at the hydrogen", pos="right", color=TWO, gap=8)
    c.text(f(0.4, -2.62), "a minus sign", pos="right", color=GAIN, gap=6)
    c.text(f(0.1, -4.5), "equal parts", pos="right", color=ONE, gap=0)
    c.text((9.55, f(7, -1.8432)[1]), "upper orbital", pos="right", gap=0, color=KINETIC)
    c.text((9.55, f(7, -1.8432)[1] - 0.42), "each time, $-1.8432$", pos="right", gap=0, color=KINETIC)
    c.text((9.55, f(7, -4.2275)[1]), "lower orbital, $-4.2275$", pos="right", gap=0)
