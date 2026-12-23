"""P4, Chapter 13, fig:jum-water-in-the-jump. The meeting over three molecules, and the clock of one molecule."""

from _p4_13 import BACK, FORWARD, FULL, card, lines, math, page, pt, ring, way

from chb.figlib import figure

HOURS = 1 / 2.5e-5 / 3600
assert round(HOURS) == 11


@figure("p4-13-water-in-the-jump", size=(FULL, 2.7), kind="drawing",
        alt="Left card: an oxonium ion, three water molecules and a hydroxide ion in a row, with small green arrows from one to the next. The time is 36 microseconds. Right card: one water molecule beside a "
            "clock with an arrow around it. The time is 11 hours.")
def water(c):
    page(c, FULL, 2.7)
    card(c, 0.05, 0.1, 8.35, 6.0)
    card(c, 8.6, 0.1, 13.4, 6.0)
    c.text((4.2, 6.35), "ions that meet", pos="center", color=FORWARD)
    c.text((11.0, 6.35), "one molecule that splits", pos="center", color=BACK)
    xs = (1.05, 2.65, 4.2, 5.75, 7.3)
    for x, s, turn in zip(xs, ("H3O+", "H2O", "H2O", "H2O", "OH-"), (-30, 40, 40, 40, 0), strict=True):
        pt.molecule(c, (x, 3.5), s, 0.38, turn)
    for a, b in zip(xs, xs[1:], strict=False):
        c.path([(a + 0.35 + (b - a - 0.7) * u, 4.35 + 0.45 * math.sin(math.pi * u)) for u in [i / 20 for i in range(21)]], color=FORWARD, width=1.4, arrow="->")
    c.label((1.05, 2.45), "\\mathrm{H_3O^+}", pos="center")
    c.label((7.3, 2.45), "\\mathrm{OH^-}", pos="center")
    c.text((4.2, 5.35), "a proton is handed on from one to the next", pos="center", color=FORWARD)
    lines(c, 4.2, 1.3, "in pure water at 25 °C the extra ions", "are gone after some 36 µs")
    pt.molecule(c, (9.75, 3.75), "H2O", 0.42, 0)
    c.circle((11.9, 3.75), 0.95, n=80, width=1.2, fill="white")
    for h in range(12):
        a = math.radians(30 * h)
        c.segment((11.9 + 0.8 * math.cos(a), 3.75 + 0.8 * math.sin(a)), (11.9 + 0.92 * math.cos(a), 3.75 + 0.92 * math.sin(a)), width=0.8)
    c.segment((11.9, 3.75), (11.9 + 0.5 * math.cos(math.radians(120)), 3.75 + 0.5 * math.sin(math.radians(120))), width=1.8)
    c.segment((11.9, 3.75), (11.9, 4.45), width=1.1)
    ring(c, (11.9, 3.75), 1.15, 85, -245, color=BACK, width=1.8)
    lines(c, 11.0, 1.3, "it waits 11 hours,", "on average")
