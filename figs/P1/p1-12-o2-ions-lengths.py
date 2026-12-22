"""P1, Chapter 12, fig:mag-o2-ions-lengths. The length of the oxygen molecule and its ions against the electrons in pi*."""

from _p1_12 import UP

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = ((1, r"\mathrm{O_2^+}", r"2\tfrac12", 111.6), (2, r"\mathrm{O_2}", "2", 120.8),
        (3, r"\mathrm{O_2^-}", r"1\tfrac12", 135), (4, r"\mathrm{O_2^{2-}}", "1", 145.2))


@figure("p1-12-o2-ions-lengths", size=(FULL, 2.5), kind="graph",
        alt="A graph of the distance between the two oxygen nuclei against the number of electrons in the pi star "
            "orbitals. One electron, O2 plus, order two and a half: 111.6 picometres. Two, O2: 120.8. Three, O2 minus: 135. "
            "Four, the peroxide in H2O2: 145.2. The length grows with each electron.")
def ions(c):
    f = ph.Frame(c, (0.4, 4.8), (100, 153), box=(0, 0, 9.6, 4.4))
    f.axes(r"\text{electrons in the two } \pi^*", "d", "", "pm", xticks=(1, 2, 3, 4), yticks=(100, 110, 120, 130, 140, 150),
           grid=False)
    c.path([f(n, d) for n, _, _, d in DATA], color="muted", width=0.6, dash="dashed")
    for n, name, order, d in DATA:
        c.point(f(n, d), r=2.6, color=UP, hollow=n == 4)
        c.label(f(n, d), name + rf"\ \ {d}", pos="above" if n == 1 else 115, gap=5)
        c.label(f(n, d), rf"\text{{order}}\ {order}", pos=(-60), gap=5, size="footnotesize", color="muted")
