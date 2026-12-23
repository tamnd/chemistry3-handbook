"""A2, Chapter 4, fig:frg-decane-fence. Decane measured: pickets 14 apart, and one that is missing."""

from _a2_04 import FULL, GREY, ION, LOST, figure, mass, page, record, tex, words


@figure("a2-04-decane-fence", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="The measured mass spectrum of decane. The coloured bars stand at 29, 43, 57, 71, 85, 99 and 113, each 14 from the next, with "
            "heights 16, 100, 90, 50, 26, 11 and 6. At 127 a dashed empty place marks the missing picket. The molecular ion at 142 has 11. "
            "Grey bars stand between the pickets.")
def fence(c):
    page(c, FULL, 2.9)
    peaks = record("DECANE", 5)
    s = mass(c, (0.3, 13.1, 1.1, 5.7), (), 20, 150, range(20, 151, 10), mark=False)
    high = {}
    for m, h in peaks:
        n = round(m)
        high[n] = h / 100
        s.bar(m, h / 100, ION if n % 14 == 1 else "ink" if n == 142 else GREY, width=2.4)
    for m in range(29, 114, 14):
        s.name(m, high[m], str(m), colour=ION)
        if m < 113:
            y = 6.65
            c.arrow((s.x(m) + 0.05, y), (s.x(m + 14) - 0.05, y), color=GREY, width=0.9, both=True)
            words(c, s.x(m + 7), y + 0.27, "14")
    s.bar(127, 0.3, LOST, width=1.3, dash="densely dashed")
    words(c, s.x(127) - 0.1, s.y(0.3) + 0.66, "127 is missing", colour=LOST)
    words(c, s.x(127) - 0.1, s.y(0.3) + 0.26, f"no loss of {tex('CH3')}", colour=LOST)
    s.name(142, high[142], "142")
