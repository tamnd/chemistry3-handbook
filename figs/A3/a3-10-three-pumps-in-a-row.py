"""A3, Chapter 10: three pumps in a row."""

from _a3_10 import ANALYTE, GREY, INK, METAL, ion, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-three-pumps-in-a-row", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="Four rooms in a row from left to right, joined by small holes. The air of the room has 100,000 pascal and a mean way "
            "of 58 nanometres. The first room has 100 pascal and 58 micrometres. The second has 0.1 pascal and 5.8 centimetres. The "
            "analyser has 0.001 pascal and 5.8 metres. A pump sits below each of the three rooms.")
def three_pumps_in_a_row(c):
    page(c, FULL, 2.6)
    data = (("the air", "$10^5$ Pa", "58 nm", 0.0), ("first room", "$100$ Pa", "58 µm", 0.45), ("second room", "$0.1$ Pa", "5.8 cm", 0.75), ("analyser", "$10^{-3}$ Pa", "5.8 m", 0.95))
    for k, (t, p, w, k0) in enumerate(data):
        x0, x1 = 0.2 + 3.3 * k, 3.4 + 3.3 * k
        c.polygon([(x0, 2.6), (x1, 2.6), (x1, 5.2), (x0, 5.2)], fill=tint(GREY, 0.55 + 0.45 * k0), color=None, layer=0)
        words(c, (x0 + x1) / 2, 5.55, t)
        words(c, (x0 + x1) / 2, 4.8, p)
        words(c, (x0 + x1) / 2, 0.75, w, ANALYTE)
        if k:
            for a, b in ((2.6, 3.65), (3.85, 5.2)):
                c.segment((x0 - 0.05, a), (x0 - 0.05, b), color=INK, width=2.6)
            c.segment((x0, 2.6), (x0 + 1.2, 2.6), color=INK, width=1.6)
            c.segment((x1 - 1.2, 2.6), (x1 - 0.1, 2.6), color=INK, width=1.6)
            c.segment((x0, 5.2), (x1 - 0.1, 5.2), color=INK, width=1.6)
            c.arrow((x0 + 1.6, 2.9), (x0 + 1.6, 1.95), color=GREY, width=1.6)
            words(c, x0 + 1.6, 1.62, "pump", "mutedtext")
    c.segment((13.25, 2.6), (13.25, 5.2), color=INK, width=1.6)
    c.polygon([(0.3, 3.95), (1.0, 3.95), (1.4, 3.75), (1.0, 3.55), (0.3, 3.55)], fill=tint(METAL, 0.4), color=INK, width=0.9)
    for x, y, r in ((1.75, 3.75, 0.17), (2.2, 3.95, 0.12), (2.25, 3.55, 0.12), (2.65, 3.75, 0.09)):
        c.circle((x, y), r, fill=tint(ANALYTE, 0.7), color=ANALYTE, width=0.8)
    for x in (3.8, 5.0, 6.2, 7.4, 8.6, 9.8, 11.0, 12.4):
        ion(c, x, 3.75, 0.1)
    words(c, 0.2, 0.3, "the mean way between two hits", "mutedtext", "right")
