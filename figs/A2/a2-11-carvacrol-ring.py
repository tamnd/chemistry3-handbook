"""A2, Chapter 11, fig:noe-ring-measured. The ring region of carvacrol, record 1154 of the BMRB, with the two steps."""

from _a2_11 import FULL, PROTON, Sheet, figure, measured, page, thin, words


@figure("a2-11-carvacrol-ring", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="The measured proton spectrum of carvacrol from 7.12 to 6.56 ppm. A doublet a at 7.03 and a doublet b at 6.72, each with a "
            "step of 7.7 Hz between its two lines, and one single line c at 6.65.")
def ring_region(c):
    page(c, FULL, 2.7)
    left, right = 7.12, 6.56
    pts = measured(left, right)
    most = max(h for _, h in pts)
    s = Sheet(c, (0.3, 13.15, 1.25, 6.4), left, right, "proton", [7.1, 7.0, 6.9, 6.8, 6.7, 6.6], "shift of the proton in ppm", PROTON, mark=False)
    top = 0.72
    c.path(thin([(s.x(v), s.y(top * h / most)) for v, h in pts]), color=PROTON, width=1.0)
    high = lambda v: top * max(h for u, h in pts if abs(u - v) < 0.006) / most
    for name, p, q in (("a", 7.0425, 7.0272), ("b", 6.7316, 6.7163)):
        y = s.y(max(high(p), high(q))) + 0.3
        for v in (p, q):
            c.segment((s.x(v), y - 0.12), (s.x(v), y + 0.12), color="ink", width=0.8)
        c.segment((s.x(p), y), (s.x(q), y), color="ink", width=0.8)
        words(c, s.x((p + q) / 2), y + 0.4, "7.7 Hz")
        words(c, s.x((p + q) / 2), y + 0.9, name, colour=PROTON, size="large")
    y = s.y(high(6.6494))
    words(c, s.x(6.6494), y + 0.4, "one line")
    words(c, s.x(6.6494), y + 0.9, "c", colour=PROTON, size="large")
