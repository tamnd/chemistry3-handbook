"""P6, Chapter 12, fig:ups-warm. One chain at one length, at two temperatures."""

from _p6_12 import ENERGY, FULL, GREY, K_B, MARK, ROOM, SMALL, WAY, graph, page, pull_for, space, words

from chb.figlib import figure


@figure("p6-12-warm-chain-pulls-harder", size=(FULL, 2.7), kind="graph",
        alt="The pull against the length for one chain at 25 and at 80 degrees. At each length the hot chain pulls 18 percent harder. "
        "At half length the forces are 7.4 and 8.8 piconewtons for links of 1 nanometre.")
def f(c):
    page(c, FULL, 2.7)
    hot, b = 353.15, 1e-9
    assert f"{hot / ROOM:.2f}" == "1.18"
    g = graph(c, (1.4, 1.35, 9.0, 5.9), (0, 0.9), (0, 30), (0, 0.2, 0.4, 0.6, 0.8), (0, 10, 20, 30), "part of the full length", "pull in pN")
    for t, color, dash in ((ROOM, WAY, None), (hot, ENERGY, "dashed")):
        k = K_B * t / b * 1e12
        top = pull_for(0.9) if 30 / k > pull_for(0.9) else 30 / k
        c.path([g(space(top * i / 200), k * top * i / 200) for i in range(201)], color=color, width=2.0, **({"dash": dash} if dash else {}))
    f = [pull_for(0.5) * K_B * t / b * 1e12 for t in (ROOM, hot)]
    assert [f"{v:.1f}" for v in f] == ["7.4", "8.8"]
    for v, color in zip(f, (WAY, ENERGY)):
        c.circle(g(0.5, v), 0.09, color=color, width=1.6, fill="white", layer=MARK)
    c.segment(g(0.5, 0), g(0.5, f[0] - 0.7), color=GREY, width=0.7, dash="dashed")
    words(c, 9.4, 5.2, "80 °C, 8.8 pN at half length", pos="right", size=SMALL, color=ENERGY)
    words(c, 9.4, 4.6, "25 °C, 7.4 pN at half length", pos="right", size=SMALL, color=WAY)
    words(c, 9.4, 3.7, "$\\frac{353}{298} = 1.18$", pos="right")
    words(c, 9.4, 2.8, "links of 1 nm, computed", pos="right", size=SMALL, color=GREY)
