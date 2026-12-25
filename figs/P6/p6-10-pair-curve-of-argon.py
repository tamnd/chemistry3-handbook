"""P6, Chapter 10, fig:vir-pair-curve. The energy of two argon atoms against their distance."""

from _p6_10 import ENERGY, FULL, GREY, MARK, SMALL, SMOOTH, STORE, graph, page, smooth_energy, words

from chb.figlib import figure


@figure("p6-10-pair-curve-of-argon", size=(FULL, 3.0), kind="graph",
        alt="A curve comes down steeply from high energies, crosses zero at 0.349 nanometres, has its lowest point of minus "
            "118 kelvin at 0.391 nanometres and goes back to zero. A dashed line for 100 kelvin lies just under zero, and one "
            "for 300 kelvin lies at plus 182. A dot on the wall marks 0.32 nanometres with about 530 kelvin.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.6, 1.3, 10.3, 6.3), (0.28, 0.8), (-200, 700), (0.3, 0.4, 0.5, 0.6, 0.7, 0.8), (-200, 0, 200, 400, 600), "distance $r$ / nm", "$u(r)/k$ / K")
    c.segment(f(0.28, 0), f(0.8, 0), color=GREY, width=0.7)
    f.curve(smooth_energy, 0.3158, 0.8, color=ENERGY, width=2.0, n=500)
    low = 2 ** (1 / 6) * SMOOTH[0]
    assert round(low, 3) == 0.391 and 520 < smooth_energy(0.32) < 540
    for t in (100, 300):
        y = f(0, t - SMOOTH[1])[1]
        c.segment((f(0.28, 0)[0], y), (f(0.8, 0)[0], y), color=STORE, width=1.2, dash="dashed")
        words(c, 10.5, y - (0.12 if t == 100 else 0), f"$kT$ at {t} K,", pos="right", color=STORE)
        words(c, 10.5, y - (0.55 if t == 100 else 0.43), "from the bottom", pos="right", size=SMALL, color=STORE)
    c.circle(f(0.32, smooth_energy(0.32)), 0.08, color=ENERGY, fill=ENERGY, layer=MARK)
    words(c, f(0.335, 0)[0], f(0, 530)[1], "0.32 nm: about 530 K", pos="right")
    c.segment(f(low, 0), f(low, -SMOOTH[1]), color=GREY, width=0.8, dash="dotted")
    words(c, *f(0.42, -165), "0.391 nm: −118 K", pos="right")
