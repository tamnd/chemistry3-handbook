"""M1, Chapter 3, fig:avg-three-views. One sample three times: the pellets, forty chains drawn by lot, and the measured curve."""

from _m1_03 import FULL, GREY, INK, MASS, NUM, ROWS, SOFT, STRIPS, Graph, averages, bold, figure, forty, frame, hill, log_axis, page, places, say, says, thread

CHAINS = forty()
CM = 4.4 / 70_000                                        # centimetres of thread for each g/mol: only the length is to scale
assert [round(v, -2) for v in averages([(1, m) for m in CHAINS])[:2]] == [12_300, 32_100] and len(CHAINS) == 40 and round(CHAINS[0], -3) == 69_000 and len(ROWS) == 57


@figure("m1-03-three-views-of-a-sample", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three panels. Left: a hand full of white pellets. Middle: forty chains as threads, sorted by length. A few are long, and most are so short that one hardly sees them. Right: the measured hill of the mass against the molar "
            "mass, with its top near 27,000 grams per mole.")
def views(c):
    page(c, FULL, 2.75)
    top = 6.55
    for x, words in ((0.1, "what you see"), (3.2, "forty chains out of it"), (8.35, "the curve")):
        say(c, x, top, bold(words), pos="right")
    frame(c, 0.1, 0.45, 2.85, 6.1, SOFT)
    for x, y in places(8, (0.4, 0.8, 2.55, 4.7), 30, 0.44):
        c.circle((x, y), 0.2, n=22, color=GREY, fill="white", width=1.0)
    say(c, 1.47, 5.6, "pellets,", color=GREY)
    say(c, 1.47, 5.18, "3 to 5 mm wide", color=GREY)
    frame(c, 3.2, 0.45, 8.0, 6.1, SOFT)
    for k, m in enumerate(CHAINS):
        thread(c, 3.4, 5.85 - 0.132 * k, CM * m, NUM, 1.2, 0.022, 0.25)
    a, b = 6.3, 6.3 + CM * 20_000
    c.segment((a, 2.3), (b, 2.3), color=INK, width=1.4)
    for x in (a, b):
        c.segment((x, 2.2), (x, 2.4), color=INK, width=1.0)
    say(c, (a + b) / 2, 1.95, "20,000 g/mol")
    says(c, 7.85, 0.75, "simulated")
    g = Graph(c, (8.65, 1.45, 13.3, 5.4), (2.8, 5.9), (0, 5.2))
    g.area(hill(), MASS, 0.75, 1.1)
    log_axis(g, name="molar mass in g/mol", grid=False)
    g.names(y="share of the mass")
    says(c, 13.3, 5.75, "measured")
    assert len(STRIPS) == 56
