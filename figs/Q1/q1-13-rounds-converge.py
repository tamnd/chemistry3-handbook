"""Q1, Chapter 13, fig:scf-rounds-converge. The miss of the energy and of the cloud after each round, on a logarithmic scale."""
from _q1_13 import END, FULL, HEH, PATH, SQUARE, TOTAL, at_first, energy, frame, math, page

from chb.figlib import figure


@figure("q1-13-rounds-converge", size=(FULL, 2.9), kind="graph",
        alt="Two falling lines on a logarithmic scale for rounds 2 to 8. The purple points, the electrons at the helium, fall from 0.3 in round 2 to about ten to the minus 7 in round 8. "
            "The black points, the energy, fall faster, from about 0.09 in round 2 to ten to the minus 12 in round 7. Both lines are straight from round 3 on.")
def misses(c):
    page(c, FULL, 2.9)
    f = frame(c, (1.5, 8.5), (-13, 0), (1.45, 1.35, 9.6, 6.6))
    f.axes("", "", xticks=range(2, 9), yticks=(0, -3, -6, -9, -12), yticklabels=("1", "$10^{-3}$", "$10^{-6}$", "$10^{-9}$", "$10^{-12}$"), over=0.25)
    c.text((5.6, 0.45), "round")
    c.text((0.1, 7.05), "distance from the end", pos="right", gap=0, color="muted")
    e = [energy(HEH, p) - energy(HEH, END) for p in PATH[:6]]    # after round 7 the miss is as small as the rounding of the computer
    n = [abs(at_first(HEH, p) - at_first(HEH, END)) for p in PATH[:7]]
    assert all(160 < a / b < 185 for a, b in zip(e[1:], e[2:], strict=False)) and all(12.5 < a / b < 14 for a, b in zip(n[1:], n[2:], strict=False))
    for values, colour in ((n, SQUARE), (e, TOTAL)):
        pts = [(i + 2, math.log10(v)) for i, v in enumerate(values)]
        c.path([f(*p) for p in pts], color=colour, width=1.5)
        for p in pts:
            f.point(*p, color=colour, r=2.4)
    c.text((10.15, f(8, math.log10(n[-1]))[1] + 0.2), "electrons at He", pos="right", gap=0, color=SQUARE)
    c.text((10.15, f(8, math.log10(n[-1]))[1] - 0.25), "13 times less", pos="right", gap=0, color=SQUARE)
    c.text((10.15, f(8, math.log10(e[-1]))[1] + 0.55), "energy, in $E_\\mathrm{h}$", pos="right", gap=0)
    c.text((10.15, f(8, math.log10(e[-1]))[1] + 0.1), "170 times less", pos="right", gap=0)
