"""P5, Chapter 2, fig:jmp-life-map. The life against the wavenumber for transition dipoles of 0.1, 1 and 10 D."""

from _p5_02 import (
    FULL,
    JUMP,
    MARK,
    SHAKE,
    TURN,
    Frame,
    figure,
    math,
    page,
    say,
    says,
)

H = 3.0


def life(place, dipole):
    return 1 / (3.136e-7 * dipole ** 2 * place ** 3)


NAMES = {-9: "1 ns", -6: "1 µs", -3: "1 ms", 0: "1 s", 3: "17 min", 6: "12 days", 9: "32 years"}


@figure("p5-02-from-dipole-to-life", size=(FULL, H), kind="graph",
        alt="A graph with powers of ten on both sides. The wavenumber goes from 1 to 100000, the life from one nanosecond to 32 years. Three straight parallel lines fall to the right, for 0.1, 1 and 10 debye. A factor of ten in the dipole moves the line by a factor of 100.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 5), (-10, 10), (2.0, 1.15, 11.2, 6.75))
    for k in range(6):
        c.segment(f(k, -10), f(k, 10), color="light", width=0.6)
        say(c, *(f(k, -10) - (0, 0.28)), ("1", "10", "100", "1000", "10,000", "100,000")[k], pos="center", size="footnotesize")
    for y, name in NAMES.items():
        c.segment(f(0, y), f(5, y), color="light", width=0.6)
        say(c, 1.88, f(0, y)[1], name, pos="left", size="footnotesize")
    c.segment(f(0, -10), f(5, -10), width=0.9)
    c.segment(f(0, -10), f(0, 10), width=0.9)
    for (lo, hi, name, colour) in ((0, 2, "turning", TURN), (2.6, 3.6, "shaking", SHAKE), (4, 5, "electron jump", JUMP)):
        a, b = f(lo, 10), f(hi, 10)
        c.segment((a[0], 6.95), (b[0], 6.95), color=colour, width=3)
        say(c, (a[0] + b[0]) / 2, 7.25, name, pos="center", color=colour, size="footnotesize")
    for d, name, dash in ((0.1, "0.1 D", "dashed"), (1, "1 D", "solid"), (10, "10 D", "dash dot")):
        pts = [(x, math.log10(life(10 ** x, d))) for x in [k / 50 for k in range(251)]]
        pts = [p for p in pts if -10 <= p[1] <= 10]
        c.path([f(*p) for p in pts], width=1.5, dash=dash)
        say(c, *((f(3.0, math.log10(life(1e3, d))) - (0.15, 0.3)) if d == 10 else (f(*pts[-1]) + (0.1, 0.1))), name, size="normalsize", pos="left" if d == 10 else "right")
    c.circle(f(math.log10(4), math.log10(life(4, 1))), 0.09, color=TURN, width=0.6, fill=TURN, layer=MARK)
    c.circle(f(math.log10(2000), math.log10(life(2000, 1))), 0.09, color=SHAKE, width=0.6, fill=SHAKE, layer=MARK)
    c.circle(f(math.log10(20000), math.log10(life(20000, 1))), 0.09, color=JUMP, width=0.6, fill=JUMP, layer=MARK)
    say(c, 0.1, 6.85, "life", color="mutedtext")
    say(c, 11.2, 0.4, "wavenumber, 1/cm", pos="left", color="mutedtext")
    says(c, 4.6, 0.4, "computed with the formula")
    assert round(life(20000, 1) * 1e6, 2) == 0.40
