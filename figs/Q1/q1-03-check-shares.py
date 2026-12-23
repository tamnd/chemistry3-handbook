"""Q1, Chapter 3, fig:ope-check-shares. Invented counts: 200 boxes of 1 nm, 0.376 eV in 128 and 3.384 eV in 72 of them."""

from _q1_03 import E1, E3, GREY, INK, W75, frame, page, text, tint

from chb.figlib import figure

H = 2.0
FOUND = {E1: 128, E3: 72}
assert sum(FOUND.values()) == 200


@figure("q1-03-check-shares", size=(W75, H), kind="graph",
        alt="A graph with two bars over the energy. The bar at 0.376 electronvolts has the height 128, the bar at 3.384 electronvolts the height 72. There is nothing at 1.504.")
def shares(c):
    page(c, W75, H)
    f = frame(c, (0, 4), (0, 150), (1.3, 1.1, 9.3, 4.3))
    f.axes("", "", "", "", xticks=(0, 0.376, 1.504, 3.384), xticklabels=["0", "0.376", "1.504", "3.384"], yticks=(0, 50, 100, 150), over=0.25, grid=True)
    for e, n in FOUND.items():
        c.path([f(e - 0.1, 0), f(e + 0.1, 0), f(e + 0.1, n), f(e - 0.1, n)], closed=True, color=INK, fill=tint(GREY, 0.35), width=1.0)
        text(c, f(e, 0)[0], f(0, n)[1] + 0.24, str(n), INK)
    text(c, 5.3, 0.3, "energy found, eV", INK)
    text(c, 1.3, 4.72, "boxes", INK)
