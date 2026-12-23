"""P4, Chapter 13, fig:jum-flash-delay. One spectrum before the flash and five after it."""

from _p4_13 import BETWEEN, END, FORMED, FULL, HIDDEN, PARENT, USED, np, page, pl, spectrum, tint, UNDER

from chb.figlib import figure

ROWS = ((None, "before"), (0.2, "0.2 µs"), (1, "1 µs"), (2, "2 µs"), (4, "4 µs"), (10, "10 µs"))


@figure("p4-13-flash-delay", size=(FULL, 3.4), kind="graph",
        alt="Six rows of spectra from 350 to 720 nanometres. Before the flash one band stands at 420. After the flash it is about half as high in all rows. A band at 530 is high after 0.2 microseconds and gone after "
            "10. A band at 640 is missing at first and grows to its full height after 10 microseconds.")
def rows(c):
    page(c, FULL, 3.4)
    x0, x1, step, high = 1.8, 12.3, 1.18, 0.95
    x = lambda w: x0 + (x1 - x0) * (w - 350) / 370
    ws = np.linspace(350, 720, 260)
    for i, (t, words) in enumerate(ROWS):
        y = 7.35 - step * i
        pts = [(x(w), y + high * spectrum(w, t)) for w in ws]
        for centre, colour in ((PARENT, USED), (BETWEEN, HIDDEN), (END, FORMED)):
            part = [(x(w), y + high * spectrum(w, t)) for w in ws if abs(w - centre) <= 55]
            c.polygon([(x(centre - 55), y), *part, (x(centre + 55), y)], fill=tint(colour, 0.7), color=None, layer=UNDER)
        c.path(pts, color="ink", width=1.3)
        c.segment((x0, y), (x1, y), color="muted", width=0.7)
        c.text((x0 - 0.15, y + 0.25), words, pos="left", gap=0)
    y = 7.35 - step * 5
    c.path([(x0, y), (x1 + 0.4, y)], width=0.9, arrow="->")
    for w in (400, 500, 600, 700):
        c.segment((x(w), y), (x(w), y - 0.1), width=0.8)
        c.text((x(w), y - 0.38), str(w), pos="center", size="footnotesize", tick=True)
    c.text((x1 + 0.4, y - 0.8), "wavelength in nm, invented bands", pos="left", gap=0, color="muted")
