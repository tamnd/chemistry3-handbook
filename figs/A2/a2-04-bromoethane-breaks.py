"""A2, Chapter 4, fig:frg-bromoethane. The twins stay as long as bromine is in the ion."""

from _a2_04 import FULL, GREY, LOST, figure, mass, page, record, tex, words


@figure("a2-04-bromoethane-breaks", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="The measured mass spectrum of bromoethane. Pairs of bars stand at 108 and 110, at 93 and 95 and at 79 and 81, each pair under "
            "one bracket. A single tall bar stands at 29 without a partner at 31. An arrow from 108 to 29 says that 79, a bromine atom, left, "
            "and a short arrow from 108 to 93 says that 15, a methyl group, left.")
def bromo(c):
    page(c, FULL, 2.9)
    peaks = record("BROMOETHANE", 4)
    s = mass(c, (0.3, 13.1, 1.1, 5.0), peaks, 20, 116, range(20, 117, 10), mark=False)
    high = {round(m): h / 100 for m, h in peaks}
    for a, b in ((79, 81), (93, 95), (108, 110)):
        y = s.y(max(high[a], high[b])) + 0.2
        c.path([(s.x(a), y - 0.1), (s.x(a), y), (s.x(b), y), (s.x(b), y - 0.1)], color="ink", width=0.8)
        words(c, s.x((a + b) / 2), y + 0.27, f"{a}, {b}")
    s.name(29, high[29], "29")
    s.bar(31, 0.62, GREY, width=1.1, dash="densely dashed")
    words(c, s.x(31) + 1.0, s.y(0.72), "no partner", colour="mutedtext")
    for m, y, t, dx in ((29, 6.35, "79, Br", 0), (93, 5.75, "15, " + tex("CH3"), 0)):
        c.arrow((s.x(108), y), (s.x(m), y), color=LOST, width=1.5)
        words(c, (s.x(108) + s.x(m)) / 2, y + 0.28, t, colour=LOST)
    c.segment((s.x(108), s.y(1) + 0.65), (s.x(108), 6.7), color=GREY, width=0.7, dash="dashed")
    c.segment((s.x(29), s.y(high[29]) + 0.5), (s.x(29), 6.7), color=GREY, width=0.7, dash="dashed")
    c.segment((s.x(93), s.y(high[93]) + 0.75), (s.x(93), 6.0), color=GREY, width=0.7, dash="dashed")
    words(c, s.x(55), 2.85, "lost: 107.9580 - 29.0390 = 78.9190".replace(" - ", r" $-$ "))
    words(c, s.x(55), 2.4, "one bromine atom: 78.9183")
