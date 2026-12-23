"""A2, Chapter 2, fig:mas-parts. Five stations of a mass spectrometer and what is still in the stream at each."""

from _a2_02 import FULL, GREY, MASS, STRUT, balls, electron, figure, page, plus


@figure("a2-02-parts-of-the-instrument", size=(FULL, 3.15), aspect="auto", kind="apparatus",
        alt="A mass spectrometer as a row of five stations: the inlet with a thin tube, the source with a wire and a beam, the "
            "voltage with two plates and a long empty track, the detector plate, and the computer with bars. Pumps stand below. A row "
            "under it shows what is in the stream: whole molecules, then ions and pieces, then only what has a charge, then a shower "
            "of electrons, and at last numbers.")
def parts(c):
    page(c, FULL, 3.15)
    c.rounded_rect(2.45, 4.25, 10.55, 6.65, 0.2, color="#64748B", width=2.0, fill="#F8FAFC")                # the empty housing
    c.path([(0.2, 5.75), (0.75, 5.75), (0.75, 5.2), (2.95, 5.2)], color="#64748B", width=3.4)
    c.path([(0.2, 5.75), (0.75, 5.75), (0.75, 5.2), (2.95, 5.2)], color="#E2E8F0", width=1.4)
    c.path([(3.25, 6.55), (3.35, 6.42), (3.55, 6.42), (3.65, 6.25), (3.85, 6.42), (3.95, 6.25), (4.15, 6.42), (4.25, 6.55)], color="#C2410C", width=1.4)
    c.segment((3.75, 6.2), (3.75, 4.5), color=GREY, width=1.0, dash="dashed")
    for x in (4.75, 5.15):
        c.rounded_rect(x, 4.5, x + 0.12, 5.0, 0.02, color="ink", width=0.6, fill="#94A3B8")
        c.rounded_rect(x, 5.4, x + 0.12, 6.35, 0.02, color="ink", width=0.6, fill="#94A3B8")
    c.arrow((5.4, 5.2), (9.6, 5.2), color=MASS, width=1.6)
    c.rounded_rect(9.85, 4.6, 10.1, 5.85, 0.04, color="ink", width=0.8, fill="#CBD5E1")
    c.path([(10.1, 5.2), (11.2, 5.2), (11.2, 5.3)], color="ink", width=1.2)
    c.rounded_rect(11.05, 4.6, 13.3, 6.45, 0.15, color="#334155", width=1.6, fill="white")
    c.segment((11.3, 4.95), (13.05, 4.95), color="ink", width=0.6)
    for x, h in ((11.55, 0.5), (11.95, 1.15), (12.4, 0.35), (12.8, 0.8)):
        c.segment((x, 4.95), (x, 4.95 + h), color=MASS, width=2.2)
    for x in (4.2, 8.1):
        c.rounded_rect(x - 0.22, 3.85, x + 0.22, 4.25, 0.02, color="#64748B", width=1.2, fill="#E2E8F0")
        c.circle((x, 3.5), 0.42, n=40, color="#64748B", width=1.4, fill="#E2E8F0")
        c.arrow((x, 3.72), (x, 3.22), color="ink", width=1.0)
    c.text((6.15, 3.5), STRUT + "pumps")
    for x, n, words in ((1.2, 1, "inlet"), (3.75, 2, "source"), (6.9, 3, "voltage and track"), (9.98, 4, "detector"), (12.17, 5, "computer")):
        c.text((x, 7.6), STRUT + str(n), color="mutedtext")
        c.text((x, 7.15), STRUT + words)
    c.segment((0, 2.8), (13.46, 2.8), color=GREY, width=0.5)
    c.text((6.73, 0.35), STRUT + "what is in the stream", color="mutedtext")
    balls(c, "propane", 0.6, 2.1, 0.23, turn=20, tilt=25)
    balls(c, "propane", 1.6, 1.3, 0.23, turn=60, tilt=15, spin=30)
    balls(c, "propane", 3.05, 2.1, 0.23, turn=20, tilt=25)
    plus(c, 2.52, 2.5, 0.14, colour=MASS)
    balls(c, "propane", 3.6, 1.2, 0.23, turn=20, tilt=25, only=(0, 1))
    plus(c, 3.12, 1.45, 0.14, colour=MASS)
    balls(c, "propane", 4.6, 2.0, 0.23, turn=20, tilt=25, only=(2,))
    balls(c, "propane", 6.2, 1.75, 0.23, turn=20, tilt=25)
    plus(c, 5.72, 2.2, 0.14, colour=MASS)
    balls(c, "propane", 7.85, 1.75, 0.23, turn=20, tilt=25, only=(0, 1))
    plus(c, 7.42, 2.15, 0.14, colour=MASS)
    for x, y in ((9.55, 1.7), (9.85, 2.0), (9.85, 1.4), (10.15, 2.3), (10.15, 1.7), (10.15, 1.1)):
        electron(c, x, y, 0.11)
    for j, words in enumerate(("29: 100", "44: 72")):
        c.text((12.17, 2.0 - 0.5 * j), STRUT + words, color=MASS)
    for x in (2.2, 5.25, 8.6, 10.95):
        c.segment((x, 0.9), (x, 2.6), color=GREY, width=0.5, dash="dotted")
