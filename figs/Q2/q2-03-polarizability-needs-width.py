"""Q2, Chapter 3, fig:bas-polarizability. The polarizability of water along its axis by HF in nine sets. Data: data/Q2/set-trials, pulled.csv."""
from _q2_03 import FULL, HF, MEASURED, SET, STRUT, WIDE, bar, figure, num, page, table


@figure("q2-03-polarizability-needs-width", size=(FULL, 3.0), kind="graph",
        alt="Nine bars that go to the right, from the smallest set to the largest. The bar of STO-3G is the shortest by far. The bars of the sets with wide functions are orange and longer than those of the sets without them. An upright black line stands at 1.50 cubic angstroms.")
def pulled(c):
    page(c, FULL, 3.0)
    x0, k = 4.6, 4.9
    data = sorted(table("set-trials", "pulled"), key=lambda r: int(r["functions"]))
    for i, r in enumerate(data):
        y, v = 6.55 - 0.65 * i, float(r["polarizability_A3"])
        colour = WIDE if r["set"].startswith("aug") else HF
        c.text((3.4, y + 0.22), STRUT + SET[r["set"]], pos="left", gap=0, color=colour)
        c.text((4.4, y + 0.22), STRUT + r["functions"], pos="left", gap=0, color="muted")
        bar(c, x0, y, x0 + k * v, y + 0.45, colour)
        c.text((x0 + 1.501 * k + 0.25, y + 0.22), STRUT + num(v, 2), pos="right", gap=0, color=colour)
    c.segment((x0 + 1.501 * k, 0.95), (x0 + 1.501 * k, 7.1), color=MEASURED, width=1.8)
    c.arrow((x0, 0.95), (x0 + 1.75 * k, 0.95), color="muted", width=0.9)
    for v in (0, 0.5, 1, 1.5):
        c.text((x0 + v * k, 0.68), STRUT + num(v, 1), size="small", color="muted")
    c.text((x0 + 0.75 * k, 0.25), STRUT + "polarizability along the axis, Å³", color="muted")
