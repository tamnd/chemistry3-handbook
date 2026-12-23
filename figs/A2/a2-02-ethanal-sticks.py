"""A2, Chapter 2, fig:mas-ethanal. The peaks of ethanal with at least three percent, from the record of Empa."""

from _a2_02 import FULL, STRUT, figure, mass, molecules, page, record


@figure("a2-02-ethanal-sticks", size=(FULL, 2.95), aspect="auto", kind="spectrum",
        alt="The mass spectrum of ethanal from m/z 24 to 46. The tallest bar is at 29 with 100, then 44 with 95, 43 with 52, 42 with "
            "16, and small bars at 41, 26, 27 and 28. The formula with its atoms, CH3, CH and O, stands between the two groups.")
def ethanal(c):
    page(c, FULL, 2.95)
    peaks = record("ACETALDEHYDE", 3)
    s = mass(c, (1.3, 13.1, 1.35, 6.75), peaks, 24, 46, range(24, 47, 2))
    for h in (0, 50, 100):
        c.tick((1.3, s.y(h / 100)), (1, 0), length=5)
        c.text((0.92, s.y(h / 100)), STRUT + str(h), color="mutedtext")
    c.segment((1.3, 1.35), (1.3, 6.75), color="ink", width=0.6)
    c.text((0.25, 7.12), STRUT + "percent", pos="right", gap=0)
    for at, h in peaks:
        s.name(at, h / 100, f"{round(at)} ({h:.0f})" if h > 10 else str(round(at)))
    molecules.skeletal(c, molecules.structure("structures/ethanal.yaml"), at=(s.x(33.6), 4.0), bond=1.0, letters="all")
