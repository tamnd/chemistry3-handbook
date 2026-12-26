"""A3, Chapter 5, fig:glw-two-bands. How well light goes into quinine, and the light that comes out."""

from _a3_05 import FOUR, FULL, GLOW, GREY, IN, ball, graph, light_in, light_out, page, words

from chb.figlib import figure


@figure("a3-05-two-bands-of-quinine", size=(FULL, 3.1), kind="spectrum",
        alt="A graph over the wavelength from 230 to 600 nanometres. Left, a violet curve with a high hill at 250 and a low "
            "one at 347.5; the part from 290 to 400 is drawn a second time four times as high, as a broken line. Four points "
            "are marked. Right, a blue band from 390 to 600 that is highest at 450. A double arrow of about 100 nanometres "
            "joins the two tops.")
def fig(c):
    page(c, FULL, 3.1)
    f = graph(c, (0.9, 1.35, 12.9, 6.1), (230, 600), (0, 1.12), (250, 300, 350, 400, 450, 500, 550, 600), (), "wavelength / nm", "how much, each on its own scale")
    most = light_in(250)
    f.curve(lambda x: light_in(x) / most, 230, 405, color=IN, width=1.9)
    f.curve(lambda x: 4 * light_in(x) / most, 293, 405, color=IN, width=1.2, dash="dashed")
    f.curve(lambda x: light_out(x), 375, 600, color=GLOW, width=1.9)
    for x, _ in FOUR:
        ball(c, *f(x, light_in(x) / most), 0.1, color=IN)
    words(c, *f(262, 1.04), "light in", pos="right", color=IN)
    words(c, *f(480, 1.04), "light out", pos="right", color=GLOW)
    words(c, *f(309, 0.8), "4 times", "as high", color=IN, line=0.4)
    p, q = f(347.5, 1.0), f(450, 1.0)
    c.arrow((p[0], p[1] - 0.6), (q[0] - 0.1, p[1] - 0.6), color="ink", width=0.9, both=True)
    c.segment((p[0], p[1] - 0.45), (p[0], f(0, 4 * light_in(347.5) / most)[1]), color=GREY, width=0.6, dash="dotted")
    words(c, (p[0] + q[0]) / 2, p[1] - 0.28, "about 100 nm")
    assert max(range(230, 601), key=light_out) == 450
