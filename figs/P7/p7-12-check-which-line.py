"""P7, Chapter 12, fig:pou-check-which-line. Four equations and four directions."""

from _p7 import STRUT, page

from chb.figlib import FULL, MARK, figure

EQUATIONS = (r"$\mathrm{MnO_2 + 4\,H^+ + 2\,e^- \rightarrow Mn^{2+} + 2\,H_2O}$", r"$\mathrm{Cu^{2+} + 2\,e^- \rightarrow Cu}$",
             r"$\mathrm{ZnO + 2\,H^+ \rightarrow Zn^{2+} + H_2O}$", r"$\mathrm{ZnO + 2\,H^+ + 2\,e^- \rightarrow Zn + H_2O}$")
LINES = ("level", "upright", "falls by 59 mV", "falls by 118 mV")


@figure("p7-12-check-which-line", size=(FULL, 2.3), kind="map",
        alt="On the left four equations with the numbers 1 to 4: manganese dioxide to Mn2+ with four hydrogen ions and two electrons; Cu2+ to copper with two electrons; zinc oxide to Zn2+ with "
            "two hydrogen ions; zinc oxide to zinc with two hydrogen ions and two electrons. On the right four lines a to d: level, upright, falling by 59 mV, falling by 118 mV.")
def which(c):
    page(c, FULL, 2.3)
    for k, (eq, name) in enumerate(zip(EQUATIONS, LINES, strict=True)):
        y = 5.0 - 1.35 * k
        c.text((0.4, y), STRUT + f"{k + 1}", pos="right", gap=0)
        c.text((0.9, y), eq, pos="right", gap=0)
        x0, x1, y0, y1 = 9.0, 10.2, y - 0.45, y + 0.45
        c.text((8.4, y), "abcd"[k], pos="right", gap=0)
        c.path([(x0, y1), (x0, y0), (x1, y0)], width=0.7, color="muted")
        p, q = (((x0, y), (x1, y)), ((9.6, y0), (9.6, y1)), ((x0, y + 0.22), (x1, y - 0.18)), ((x0, y1 - 0.05), (x1, y0 + 0.08)))[k]
        c.segment(p, q, width=1.9, color="accent", layer=MARK)
        c.text((10.4, y), STRUT + name, pos="right", gap=1)
