"""A2, Chapter 4, fig:frg-subtract. Arrows from the molecular ion of hexane to four peaks: their length is what left."""

from _a2_04 import FULL, GREY, LOST, MASS, figure, mass, page, record, tex, words

GAPS = ((71, "CH3"), (57, "C2H5"), (43, "C3H7"), (29, "C4H9"))


@figure("a2-04-subtract", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="The measured mass spectrum of hexane with bars from 27 to 86. Above it four arrows start at 86, the molecular ion, and go to "
            "the left: 15, a methyl group, to 71; 29, an ethyl group, to 57; 43, a propyl group, to 43; and 57, a butyl group, to 29.")
def subtract(c):
    page(c, FULL, 3.2)
    peaks = record("N_HEXANE", 5)
    s = mass(c, (0.4, 13.0, 1.1, 4.6), peaks, 20, 92, (20, 30, 40, 50, 60, 70, 80, 90), mark=False)
    high = {round(m): h / 100 for m, h in peaks}
    for m, dx in ((29, 0), (43, 0), (57, 0), (71, 0), (86, 0)):
        s.name(m, high[m], str(m), dx=dx)
    c.segment((s.x(86), s.y(high[86]) + 0.5), (s.x(86), 7.95), color=GREY, width=0.7, dash="dashed")
    for k, (m, name) in enumerate(GAPS):
        y = 5.45 + 0.68 * k
        c.segment((s.x(m), s.y(high[m]) + 0.5), (s.x(m), y), color=GREY, width=0.7, dash="dashed")
        c.arrow((s.x(86), y), (s.x(m), y), color=LOST, width=1.5)
        words(c, (s.x(86) + s.x(m)) / 2 + (0 if k else 0.05), y + 0.27, f"{86 - m}, {tex(name)}", colour=LOST)
    words(c, 12.8, 2.5, tex("C6H14", "+"), colour=MASS)
