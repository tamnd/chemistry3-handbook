"""A1, Chapter 12, fig:elc-summary. From the ion to the number, with the fault that waits at each station."""

from _a1_12 import ANALYTE, RIGHT, STRUT, WRONG, beaker, box, davies, ion, meter, page, tint

from chb.figlib import FULL, figure

HALF = 100 * (1 - round(davies(2, 0.103), 3) / round(davies(2, 0.003), 3))
assert f"{HALF:.0f} {100 * (10 ** (1 / 59.16) - 1):.0f} {100 * (10 ** 0.07 - 1):.0f} {10 ** 0.5:.0f}" == "53 4 17 3"
FAULTS = (("it hides, or stands", "in a crowd", "calcium: 53 \\% less"), ("the plug, a cable", "a dry ball", "1 mV is 4 \\%"),
          ("an old line,", "a cold buffer", "2.9 for 2.4: 3 times"), ("drift that nobody", "looked for", "0.07 is 17 \\%"))


@figure("a1-12-summary-ion-to-number", size=(FULL, 2.7), aspect="auto", kind="map",
        alt="Four stations in a row: an ion, a voltage, a line, a number. Under each one its fault: it hides or stands in a crowd, calcium 53 percent less; the plug, a cable, a dry ball, 1 mV is 4 percent; an "
            "old line or a cold buffer, 2.9 for 2.4 is 3 times the acid; drift that nobody looked for, 0.07 is 17 percent.")
def summary(c):
    page(c, FULL, 2.7)
    w, gap = 2.85, 0.65
    for k, (head, fault) in enumerate(zip(("an ion", "a voltage", "a line", "a number"), FAULTS, strict=True)):
        x = 0.05 + k * (w + gap)
        m = x + w / 2
        c.text((m, 6.5), STRUT + head)
        box(c, x, 3.6, x + w, 6.1, RIGHT if k == 2 else "ink")
        if k:
            c.arrow((x - gap + 0.06, 4.85), (x - 0.06, 4.85), color="ink", width=1.4)
        c.segment((m, 3.55), (m, 3.05), color=WRONG, width=1.2)
        c.rounded_rect(x, 0.35, x + w, 3.0, 0.12, color=WRONG, width=0.9, fill=tint(WRONG, 0.94))
        for i, words in enumerate(fault):
            c.text((m, 2.5 - 0.8 * i), STRUT + words, size="small", color=WRONG if i == 2 else "ink")
        if k == 0:
            beaker(c, m, 3.8, 1.9, 1.9, 0.72, "#D9B300")
            for a, b in ((-0.5, 4.2), (0.35, 4.35), (-0.1, 4.8)):
                ion(c, m + a, b, 1, 0.17)
        elif k == 1:
            c.text((m, 4.85), "242 mV")
        elif k == 2:
            c.path([(m - 0.95, 5.8), (m - 0.95, 3.95), (m + 1.0, 3.95)], color="ink", width=1.0)
            c.path([(m - 0.75, 5.75), (m + 0.75, 3.95)], color=RIGHT, width=1.8)
            c.path([(m - 0.95, 5.15), (m - 0.25, 5.15), (m - 0.25, 3.95)], color=ANALYTE, width=1.1, dash="dashed")
        else:
            meter(c, m, 4.85, "pH 2.41", 2.3, 0.95)
