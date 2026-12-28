"""T4, Chapter 9, fig:crk-problem-propane. The Gibbs energy of two ways for propane against the temperature."""

from _t4_09 import FEED, GREY, figure, graph, says, words

W, H = 4.77, 2.8
gibbs = lambda h, t: h - 0.130 * (t + 273.15)                                                   # noqa: E731
assert abs(gibbs(82, 358)) < 0.2 and abs(gibbs(125, 688)) < 0.2


@figure("t4-09-problem-propane", size=(W, H), aspect="auto", kind="graph",
        alt="Two parallel falling lines of the Gibbs energy between 200 and 900 degrees. Line 1 is the upper one and crosses zero at about 690 degrees. "
            "Line 2 is the lower one and crosses zero at about 360 degrees.")
def views(c):
    c.view(0, 2.54 * W, 0, 2.54 * H)
    g = graph(c, (1.5, 1.35, 11.0, 6.0), (200, 900), (-80, 80), [200, 300, 400, 500, 600, 700, 800, 900], [-80, -40, 0, 40, 80], "temperature in °C", "Gibbs energy in kJ/mol")
    c.path([g(200, 0), g(900, 0)], color="ink", width=1.1)
    c.path([g(500, -80), g(500, 80)], color=GREY, width=0.9, dash="dashed")
    for h, ink, name in ((125, "#6D28D9", "1"), (82, FEED, "2")):
        c.path([g(200, gibbs(h, 200)), g(900, gibbs(h, 900))], color=ink, width=1.9)
        words(c, 11.25, g(900, gibbs(h, 900))[1], name, colour=ink)
    says(c, 11.9, 0.2, "computed")
