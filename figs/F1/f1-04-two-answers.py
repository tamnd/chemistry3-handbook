"""F1, Chapter 4, fig:slo-two-answers. One curve and two slopes: from May to September, and from May to May."""

from _f1_04 import AIR, CO2, GROWTH, OTHER, SLOPE, YEAR, air, chord

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-04-two-answers", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The carbon dioxide of the air at Mauna Loa from January 2024 to December 2025, month by month. A straight line "
            "from May 2024 to May 2025 rises with the slope 3.04 ppm per year. A second line from May 2025 to September "
            "2025 falls with the slope 16.5 ppm per year.")
def two_answers(c):
    ph.plot_frame(c, 2024, 2026, 420, 432, x="", y=r"\mathrm{CO_2}", yunit="ppm", xticks=(2024, 2025, 2026),
                  yticks=(420, 424, 428, 432))
    on = (YEAR >= 2024) & (YEAR < 2026)
    pts = list(zip(YEAR[on], CO2[on], strict=True))
    c.path(pts, color=AIR, width=0.5)
    c.points(pts, color=AIR, r=1.6)
    first, top, low = air(2024, 5), air(2025, 5), air(2025, 9)
    assert round(GROWTH, 2) == 3.04 and round(chord(top, low), 1) == -16.5
    c.segment(first, top, color=OTHER, width=1.6)
    c.segment(top, low, color=SLOPE, width=1.6)
    c.points([first, top, low], color="ink", r=2.2)
    c.label((2024.83, 428.7), r"+3.04\,\mathrm{ppm/yr}", pos="above", color=OTHER)
    c.label((2025.54, 425.6), r"-16.5\,\mathrm{ppm/yr}", pos="left", color=SLOPE)
    for p, words, pos in ((first, "May 2024", "above left"), (top, "May 2025", "above"), (low, "Sept. 2025", "below")):
        c.text(p, words, pos=pos, gap=4)
