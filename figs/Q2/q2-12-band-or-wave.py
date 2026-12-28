"""Q2, Chapter 12, fig:err-band-or-wave. Four computed waves of carbon monoxide beside two measured numbers: the band and the wave of a perfect spring."""
from _q2_12 import FULL, HF, HYBRID, INK, SLOPE, WAVE, computed, figure, frame, lines, page, rows

BAND, SPRING = 2143.23, 2169.81                    # Huber and Herzberg: the step from 0 to 1, and the wave of the perfect spring
WAVES = {r["method"]: int(r["wave_per_cm"]) for r in rows("Q2", "carbon-monoxide-wave", "extract", "waves.csv")}


def signed(v):
    return f"{v:+.0f}".replace("-", "−")


@figure("q2-12-band-or-wave", size=(FULL, 2.7), kind="graph",
        alt="A graph with four rows and an axis from 2100 to 2450 waves per centimetre. A full vertical line marks the band at 2143, a dashed one the perfect spring at 2170. The computed marks are HF 2425, PBE 2127, B3LYP 2212 and CCSD(T) 2153. "
            "Two columns give the errors. Against the band they are +282, -16, +69 and +10. Against the spring they are +255, -43, +42 and -17.")
def chart(c):
    page(c, FULL, 2.7)
    f = frame(c, (2100, 2450), (0.3, 4.7), (1.9, 1.15, 9.3, 5.4))
    f.axes("", "", xticks=(2100, 2200, 2300, 2400), yticks=(), over=0)
    c.segment(f(BAND, 0.3), f(BAND, 4.7), color=INK, width=1.6)
    c.segment(f(SPRING, 0.3), f(SPRING, 4.7), color=INK, width=1.6, dash="dashed")
    lines(c, f(BAND, 0)[0] + 0.1, 6.0, "band", pos="left")
    lines(c, f(SPRING, 0)[0] - 0.05, 6.0, "perfect spring", pos="right")
    lines(c, 11.45, 6.45, "error against")
    lines(c, 10.55, 5.9, "band")
    lines(c, 12.35, 5.9, "spring")
    assert [signed(v - BAND) for v in WAVES.values()] == ["+282", "−16", "+69", "+10"] and [signed(v - SPRING) for v in WAVES.values()] == ["+255", "−43", "+42", "−17"]
    for y, (name, v), color in zip((4, 3, 2, 1), WAVES.items(), (HF, SLOPE, HYBRID, WAVE), strict=True):
        lines(c, 0.1, f(2100, y)[1], name, pos="right", color=color)
        computed(c, f(v, y), color, r=2.8)
        for x, judge in ((10.55, BAND), (12.35, SPRING)):
            lines(c, x, f(2100, y)[1], signed(v - judge), color=color)
    lines(c, 5.6, 0.25, "wavenumber, 1/cm")
