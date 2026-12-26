"""P7, Chapter 12, fig:pou-three-fields-meet. The wedge of magnetite, enlarged."""

from _p7 import page
from _p7_12 import MARK, form, middle, paper, say

from chb.figlib import figure

W = 4.77


@figure("p7-12-three-fields-meet", size=(W, 3.0), kind="graph",
        alt="The middle of the map of iron, pH 6 to 10. Iron, dissolved iron and magnetite meet at pH 8.45 and -0.586 volts. Dissolved iron, magnetite and Fe2O3 meet at pH 6.75 and "
            "-0.185 volts. Magnetite is the wedge that opens to the right.")
def meet(c):
    page(c, W, 3.0)
    f = paper(c, (1.6, 1.2, 11.4, 6.8), y=(-0.8, 0), yt=(-0.8, -0.6, -0.4, -0.2, 0), x=(6, 10), xt=(6, 7, 8, 9, 10))
    p1, p2 = middle(c, f)
    for p in (p1, p2):
        c.circle(f(*p), 0.1, color="accent", fill="accent", layer=MARK)
    say(c, f(p1[0] + 0.02, p1[1] - 0.03), "pH 8.45, −0.586 V", pos="below left", gap=2)
    say(c, f(p2[0] + 0.05, p2[1] + 0.02), "pH 6.75, −0.185 V", pos="above right", gap=2)
    form(c, f(6.9, -0.47), r"$\mathbf{Fe^{2+}}$")
    form(c, f(8.75, -0.44), r"$\mathbf{Fe_3O_4}$")
    form(c, f(9.2, -0.17), r"$\mathbf{Fe_2O_3}$")
    form(c, f(9.0, -0.74), r"$\mathbf{Fe}$")
