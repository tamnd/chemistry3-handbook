"""P1, Chapter 12, fig:mag-lab-spectra. Seven electrons of N2 and O2: what frees them, and what the bond does then."""

from _p1_12 import DOWN, UP

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

N2, O2 = 109.77, 120.75                    # pm, the molecules at rest
POINTS = (("a", 15.58, 111.64 - N2, 1), ("b", 16.70, 117.49 - N2, 1), ("c", 18.75, 107.42 - N2, 1),
          ("d", 12.07, 111.64 - O2, 0), ("e", 16.10, 138.14 - O2, 0), ("f", 17.05, 140.91 - O2, 0),
          ("g", 18.17, 127.96 - O2, 0))
assert [round(p[2], 2) for p in POINTS] == [1.87, 7.72, -2.35, -9.11, 17.39, 20.16, 7.21]


@figure("p1-12-lab-spectra", size=(FULL, 3.0), kind="graph",
        alt="A graph. To the right the energy that frees an electron, from 11 to 20 electronvolts; upwards the change of the "
            "bond length, from minus 12 to plus 24 picometres. Oxygen has d at 12.07 with minus 9.1, e at 16.10 with plus 17.4, f "
            "at 17.05 with plus 20.16 and g at 18.17 with plus 7.2. Nitrogen has a at 15.58 with plus 1.9, b at 16.70 with plus "
            "7.7 and c at 18.75 with minus 2.35.")
def lab_spectra(c):
    f = ph.Frame(c, (11, 20), (-12, 24), box=(0, 0, 10.6, 5.6))
    c.polygon([f(11, 0), f(20, 0), f(20, 24), f(11, 24)], fill=tint(DOWN, 0.93), color=None)
    c.polygon([f(11, -12), f(20, -12), f(20, 0), f(11, 0)], fill=tint(UP, 0.93), color=None)
    f.axes(r"\text{energy}", r"\text{change of the length}", "eV", "pm", xticks=(12, 14, 16, 18, 20), yticks=(-10, 0, 10, 20),
           grid=False)
    c.segment(f(11, 0), f(20, 0), color="ink", width=0.7)
    c.text(f(11.15, 21.5), "it held the atoms together", pos="right", gap=2)
    c.text(f(14.2, -9.8), "it pushed them apart", pos="right", gap=2)
    for name, e, d, full in POINTS:
        c.point(f(e, d), r=3.0, color=DOWN if d > 0 else UP, hollow=not full)
        c.label(f(e, d), rf"\mathit{{{name}}}", pos="right", gap=5)
    c.point(f(11.4, 17.0), r=3.0, color="ink", hollow=False)
    c.label(f(11.4, 17.0), r"\mathrm{N_2}", pos="right", gap=5)
    c.point(f(12.7, 17.0), r=3.0, color="ink", hollow=True)
    c.label(f(12.7, 17.0), r"\mathrm{O_2}", pos="right", gap=5)
