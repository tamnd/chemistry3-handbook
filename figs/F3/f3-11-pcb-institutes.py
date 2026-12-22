"""F3, Chapter 11, fig:man-pcb-institutes. Six values with bars that do not reach each other."""

from _f3_11 import IN, OUT, PCB, join, tint

from chb.figlib import WIDE, figure


def bars(c, x0, y, values, extra=0.0, step=0.62, color=IN, r=2.8):
    """The values with their bars; with an extra scatter the longer bar stands behind in a light colour."""
    for k, (_, v, u) in enumerate(values):
        x = x0 + step * k
        if extra:
            long = (u * u + extra * extra) ** 0.5
            c.segment((x, y(v - long)), (x, y(v + long)), color=tint(OUT, 0.35), width=1.2)
            for e in (-long, long):
                c.segment((x - 0.07, y(v + e)), (x + 0.07, y(v + e)), color=tint(OUT, 0.35), width=1.2)
        c.segment((x, y(v - u)), (x, y(v + u)), color=color, width=1.6)
        for e in (-u, u):
            c.segment((x - 0.07, y(v + e)), (x + 0.07, y(v + e)), color=color, width=1.2)
        c.point((x, y(v)), color=color, r=r)


@figure("f3-11-pcb-institutes", size=(WIDE, 2.4), kind="graph",
        alt="Six dots with bars on an axis from 31 to 37. IRMM 34.3, KRISS 32.9, NARL 34.5, NIST 32.4, NMIJ 31.9 and NRC 35.8. The bars of NIST, "
            "NMIJ and NRC are short and far from each other. A narrow band at 33.3 marks the weighted mean, and no short bar touches it.")
def pcb(c):
    def y(v):
        return 2.1 * (v - 31) / 6
    m, u, *_ = join(PCB)
    right = 4.1
    c.polygon([(0, y(m - u)), (right, y(m - u)), (right, y(m + u)), (0, y(m + u))], fill=tint(OUT, 0.75), color=tint(OUT, 0.75), width=0.2)
    c.segment((0, y(m)), (right, y(m)), color=OUT, width=1.0)
    c.text((right, y(m)), "33.30(18)", pos="right", gap=3, color=OUT)
    assert all(abs(v - m) > w + u for name, v, w in PCB if name in ("NIST", "NMIJ", "NRC"))
    c.segment((0, y(31)), (0, y(37)), width=0.6)
    for t in range(31, 38):
        c.tick((0, y(t)), direction=(1, 0))
        c.label((0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
    c.text((0, y(37)), "PCB 28, µg in 1 kg", pos="above right", gap=2)
    bars(c, 0.45, y, PCB)
    for k, (name, *_) in enumerate(PCB):
        c.text((0.45 + 0.62 * k, y(31) - 0.12), name, pos="center", size="footnotesize")
