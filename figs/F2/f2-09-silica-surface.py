"""F2, Chapter 9, fig:tlc-silica-surface. The OH groups of silica hold a molecule of ethanol and let hexane pass."""

import math

from _f2_09_plate import page, tint

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

RISE = 0.42


def chain(c, at, n, r, turn=0.0, end=False):
    """A chain of n carbon atoms as balls with the small balls of hydrogen, and an OH at the end if asked. Gives the place of the last hydrogen."""
    a = math.radians(turn)

    def q(u, v):
        return (at[0] + u * math.cos(a) - v * math.sin(a), at[1] + u * math.sin(a) + v * math.cos(a))

    step = 1.25 * r
    zig = [q(step * i, 0.45 * r * (-1) ** i) for i in range(n + (1 if end else 0))]
    small = []
    for i in range(n):
        s = (-1) ** i
        small += [q(step * i - 0.42 * r, s * 1.35 * r), q(step * i + 0.42 * r, s * 1.35 * r)]
    small.append(q(-1.15 * r, 0.1 * r))
    count = 2 * n + 1
    if not end:
        small.append(q(step * (n - 1) + 1.15 * r, 0.45 * r * (-1) ** (n - 1) * 0.3))
        count += 1
    assert len(small) == count == (2 * n + 1 if end else 2 * n + 2)
    for z in small:
        ch.atom(c, z, "H", r=0.55 * r, show="none")
    last = None
    if end:
        last = q(step * n + 0.95 * r, 0.45 * r * (-1) ** n + 0.75 * r)
        ch.atom(c, last, "H", r=0.55 * r, show="none")
    for i, z in enumerate(zig):
        ch.atom(c, z, "O" if end and i == n else "C", r=0.92 * r, show="none")
    return zig[-1], last


@figure("f2-09-silica-surface", size=(WIDE, 2.5), kind="particles",
        alt="A wall of silica with five OH groups that point upward. A molecule of ethanol is held by a dotted line between its oxygen atom and the hydrogen atom of one OH group. "
            "A molecule of hexane passes above in the liquid, with an arrow in the direction of the flow.")
def silica_surface(c):
    page(c, WIDE, 2.5)
    x0, x1 = 0.3, 10.5
    c.path([(x0, 1.7), (x1, 1.7), (x1, 5.95), (x0, 5.95)], closed=True, fill=tint("#5C7FA3", 0.88), color=None)
    c.path([(x0, 0.75), (x1, 0.75), *reversed([(x0 + (x1 - x0) * i / 60, 1.7 + 0.05 * math.sin(i * 0.9)) for i in range(61)])], closed=True, fill="#E6E1D6", color="#8A7F6A", width=0.9)
    c.text((5.4, 1.08), "silica", gap=0)
    tops = []
    for i in range(5):
        x = 1.3 + 2.05 * i
        c.segment((x, 1.6), (x, 2.0), width=1.3)
        s = 1 if i % 2 == 0 else -1
        h = (x + 0.26 * s, 2.46)
        ch.atom(c, h, "H", r=0.17, show="none")
        ch.atom(c, (x, 2.12), "O", r=0.27, show="none")
        tops.append(h)
    c.text((0.7, 2.85), "OH", gap=0, size="footnotesize")
    c.segment((0.8, 2.68), (1.08, 2.3), color="muted", width=0.6)
    o, _ = chain(c, (4.2, 4.05), 2, 0.3, turn=-28, end=True)
    n = 6
    a, b = tops[2], o
    for j in range(1, n):
        t = 0.12 + 0.66 * j / n
        c.circle((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), 0.03, fill="ink", color=None)
    c.text((1.35, 4.35), "ethanol, held", gap=0, pos="right", size="footnotesize")
    chain(c, (6.35, 4.85), 6, 0.3, turn=0)
    c.arrow((8.95, 4.85), (9.95, 4.85), width=1.6)
    c.text((7.3, 4.05), "hexane, goes on", gap=0, size="footnotesize")
    c.text((0.5, 5.6), "liquid", gap=0, pos="right", size="footnotesize", color="mutedtext")
    c.text((5.4, 0.35), "The liquid flows to the right. Dots: a hydrogen bond.", gap=0, size="footnotesize")
