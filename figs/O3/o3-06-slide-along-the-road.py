"""O3, Chapter 6: slide along the road."""

from _o3_06 import IN, MODELS, PASS, np, page, words

from chb.figlib import FULL, figure


@figure("o3-06-slide-along-the-road", size=(FULL, 2.5), aspect="auto", kind="energy-profile",
        alt="Four energy curves from one start. Their ends are higher, equal, lower and much lower than the start. A dashed line joins the four tops: from curve to curve the top is "
            "lower and nearer to the start.")
def slide_along_the_road(c):
    page(c, FULL, 2.5)
    room = lambda x, g: (1.4 + 8.0 * x, 2.35 + 0.0335 * g)
    tops = []
    for g, colour in ((40, MODELS["B"]), (0, "ink"), (-20 * 2, MODELS["A"]), (-60, IN)):
        x = np.linspace(0, 1, 80)
        c.path([room(a, g * a + 240 * a * (1 - a)) for a in x], color=colour, width=1.4)
        t = 0.5 + g / 480
        tops.append(room(t, g * t + 240 * t * (1 - t)))
        words(c, 9.6, room(1, g)[1], {40: "goes up", 0: "level", -40: "goes down", -60: "goes far down"}[g], colour, "right")
    c.path(tops, color=PASS, width=1.0, dash="dashed")
    for p in tops:
        c.circle(p, 0.09, fill=PASS, color=PASS)
    c.arrow((tops[0][0] - 0.1, tops[0][1] + 0.35), (tops[-1][0] - 0.25, tops[-1][1] + 0.3), color=PASS, width=1.0)
    words(c, 3.6, 5.6, "lower and earlier", PASS)
    c.path([(1.0, 5.9), (1.0, 0.7), (9.5, 0.7)], color="ink", width=0.7)
    words(c, 5.2, 0.35, "along the road")
    c.text((0.65, 3.4), r"\rotatebox{90}{energy}", gap=0)
    words(c, 1.4, 2.0, "start")
