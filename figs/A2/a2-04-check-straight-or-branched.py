"""A2, Chapter 4, fig:frg-check-shapes. Three isomers of hexane and three short lists of peaks, not in the same order."""

from _a2_04 import FULL, GREY, SINGLE, figure, mass, page, put, words


@figure("a2-04-check-straight-or-branched", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="Above, the formulas of 2-methylpentane, 3-methylpentane and 2,2-dimethylbutane. Below, three small mass spectra. A: 43 with 100, 57 "
            "with 98, 71 with 77 and no bar at 86. B: 57 with 100, 71 with 6, 86 with 3. C: 42 with 54, 43 with 100, 57 with 10, 71 with 27, 86 with 3.")
def shapes(c):
    page(c, FULL, 3.2)
    for k, name in enumerate(("2-methylpentane", "3-methylpentane", "2-2-dimethylbutane")):
        x = 2.25 + 4.5 * k
        put(c, name, x, 6.95, 0.62)
        words(c, x, 5.85, {"2-2-dimethylbutane": "2,2-dimethylbutane"}.get(name, name))
    c.segment((0.2, 5.45), (13.2, 5.45), color="light", width=0.6)
    for k, (t, name) in enumerate((("A", "2,2-dimethylbutane"), ("B", "3-methylpentane"), ("C", "2-methylpentane"))):
        x0, peaks = 0.25 + 4.5 * k, SINGLE[name]
        s = mass(c, (x0, x0 + 4.0, 1.25, 4.3), peaks, 36, 94, (40, 50, 60, 70, 80, 90), mark=False)
        for m, h in peaks:
            s.name(m, h / 100, f"{h}", dx=-0.16 if m == 42 else 0.08 if m == 43 and t == "C" else 0)
        if t == "A":
            s.bar(86, 0.14, GREY, width=1.1, dash="densely dashed")
            words(c, s.x(85), s.y(0.14) + 0.25, "nothing", colour="mutedtext")
        words(c, x0 + 3.75, 4.5, t, size="large")
