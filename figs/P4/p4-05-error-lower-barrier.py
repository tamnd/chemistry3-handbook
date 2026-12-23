"""P4, Chapter 5, fig:war-error-lower-barrier. The same path at 25 and at 35 °C, and the share with 53 kJ/mol or more."""

from _p4_05 import COLD, GREY, INK, WARM, WIDE, ZERO, R, frame, math, page, tag, text

from chb.figlib import figure

H, E = 2.9, 53
share = lambda t: math.exp(-E * 1e3 / R / (t + ZERO))      # noqa: E731
assert [f"{share(t):.1e}" for t in (25, 35)] == ["5.2e-10", "1.0e-09"]
path = lambda u: 24 - 44 / (1 + math.exp(-16 * (u - 0.6))) + (77 - 24 + 44 / (1 + math.exp(-16 * (0.45 - 0.6)))) * math.exp(-((u - 0.45) / 0.15) ** 2)


@figure("p4-05-error-lower-barrier", size=(WIDE, H), kind="energy-profile",
        alt="One curve of energy along the path, from the start over a hill to the end. A thick blue curve and a thin red one lie on top of each other: 25 and 35 degrees. Two cards above the hill: "
            "5.2 and 10 in ten billion have enough energy.")
def same(c):
    page(c, WIDE, H)
    f = frame(c, (0, 1), (-30, 110), (0.8, 0.8, 9.9, 7.0))
    c.arrow(f(0, -30), f(0, 108), width=0.9)
    c.arrow(f(0, -30), f(1.03, -30), width=0.9)
    text(c, *f(0, 106), "energy", "ink", "right", gap=5)
    text(c, *f(0.5, -30), "path of the reaction", "ink", "below", gap=5)
    f.curve(path, 0.02, 0.98, color=COLD, width=4.2, n=160)
    f.curve(path, 0.02, 0.98, color=WARM, width=1.5, n=160)
    s, top = path(0.02), max(path(i / 500) for i in range(500))
    assert abs(top - s - E) < 1.5
    x = max(range(500), key=lambda i: path(i / 500)) / 500
    c.segment(f(0.03, s), f(0.66, s), color=GREY, width=0.7, dash="dashed")
    c.arrow(f(x, s), f(x, top - 2), color=INK, width=1.1)
    text(c, *f(x, s + 21), "53", INK, "right", gap=5)
    text(c, *f(x, s + 9), "kJ/mol", INK, "right", gap=5, size="footnotesize")
    text(c, *f(0.1, s), "start", "ink", "below", gap=7, size="footnotesize")
    text(c, *f(0.92, path(0.92)), "end", "ink", "above", gap=7, size="footnotesize")
    y = f(0, 97)[1]
    tag(c, 5.0, y, r"25\,°C: 5 in $10^{10}$", COLD, "footnotesize", 2.9)
    tag(c, 8.3, y, r"35\,°C: 10 in $10^{10}$", WARM, "footnotesize", 3.1)
