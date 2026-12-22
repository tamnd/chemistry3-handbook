"""P1, Chapter 10, fig:lew-length-and-price. Length and energy of the bond between two carbon atoms against the number of pairs."""

from _p1_10 import LENGTH, MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LEN = {1: LENGTH["C2H6"], 1.5: LENGTH["C6H6"], 2: LENGTH["C2H4"], 3: LENGTH["C2H2"]}
# mean bond energies in kJ/mol from thermo/nbs270.yaml, page 270-3, with a C-H bond as in methane
C, H = 716.682, 217.965
CH = (C + 4 * H + 74.81) / 4
E = {n: 2 * C + h * H - f - h * CH for n, h, f in ((1, 6, -84.68), (2, 4, 52.26), (3, 2, 226.73))}
assert [round(E[k]) for k in (1, 2, 3)] == [331, 590, 811]
NAME = {1: "ethane", 1.5: "benzene", 2: "ethene", 3: "ethyne"}


@figure("p1-10-length-and-price", size=(FULL, 2.5), panels=2, aspect="auto", kind="graph",
        alt="Two graphs against the number of shared pairs between two carbon atoms. Left, the length falls: 153.6 picometres for "
            "one pair, 139.7 for one and a half in benzene, 133.9 for two and 120.3 for three. Right, the energy grows: 331, 590 "
            "and 811 kilojoules per mole for one, two and three pairs, a little less than in proportion.")
def length_and_price(a, b):
    f = ph.Frame(a, (0.5, 3.5), (110, 160))
    f.axes("n", "d", "", "pm", xticks=(1, 2, 3), yticks=range(110, 161, 10), grid=False)
    f.curve((list(LEN), list(LEN.values())), color=MARK, width=0.9)
    for n, d in LEN.items():
        f.point(n, d, color=MARK)
        a.text((n, d), f"{NAME[n]} {d}", pos="above right", gap=3)
    a.caption = "the length"
    g = ph.Frame(b, (0, 3.5), (0, 1000))
    g.axes("n", "D", "", "kJ/mol", xticks=(0, 1, 2, 3), yticks=range(0, 1001, 200), grid=False)
    g.curve(([0, 3], [0, 3 * E[1]]), color="muted", width=0.8, dash="dashed")
    g.curve((list(E), list(E.values())), color=MARK, width=0.9)
    for n, d in E.items():
        g.point(n, d, color=MARK)
        b.text((n, d), f"{d:.0f}", pos="below right", gap=3)
    b.text((2.45, 2.45 * E[1]), "in proportion", pos="above left", gap=2, color="muted")
    b.caption = "the energy"
