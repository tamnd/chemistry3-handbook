"""I2, Chapter 7, fig:hmp-foretold. The stabilization times the measured gaps, in kJ/mol."""

from _i2_07 import GREY, d, foretold, frame, gap, mark, page, row_axis, say
from chb.figlib import FULL, figure


@figure("i2-07-two-humps-foretold", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Foretold stabilization of the two plus ions with six water: calcium 0, vanadium 181, chromium 100, manganese 0, iron 50, cobalt 89, nickel 122, copper 89, zinc 0 kJ/mol. The first gap of each stands below, from 12,600 for vanadium to 8500 "
            "for manganese and nickel. Scandium and titanium have no gap.")
def two_humps_foretold(c):
    page(c, FULL, 2.7)
    g = frame(c, (-0.5, 10.5), (0, 205), (1.7, 1.55, 13.2, 6.1))
    g.axes("", "", xticks=(), yticks=(0, 50, 100, 150, 200), over=0.0, grid=False)
    row_axis(c, g, 1.55, 0, electrons=False)
    line_ = [(0, 0)] + [(d(m), foretold(m)) for m in ("V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu")] + [(10, 0)]
    c.path([g(*p) for p in line_[1:]], color=GREY, width=1.1)
    c.segment(g(0, 0), g(3, foretold("V")), color=GREY, width=1.0, dash="dashed")
    for metal in ("Ca", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"):
        x, y = g(d(metal), foretold(metal))
        mark(c, (x, y), metal, 0.12)
        say(c, x + (0.42 if metal in ("Cr", "Cu") else 0), y + (0.2 if metal in ("Cr", "Cu") else 0.36), f"{foretold(metal):.0f}", bold=True)
        if metal not in ("Ca", "Zn"):
            say(c, x, 0.65, f"{gap(metal):,}" if gap(metal) >= 10000 else str(gap(metal)), small=True, hue="muted")
    c.label((0.1, 0.65), r"\Delta_\mathrm{o}\ \mathrm{in\ cm^{-1}}", pos="right", gap=0, size="footnotesize", color="muted")
    say(c, 0.1, 6.5, "foretold, in kJ/mol", pos="right", hue="muted")
