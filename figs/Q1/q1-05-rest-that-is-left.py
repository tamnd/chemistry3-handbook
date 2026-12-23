"""Q1, Chapter 5, fig:hat-rest-that-is-left. Computed minus measured wavelength in parts in a million, for four lines of two atoms."""

from _q1_05 import HEAVY, INK, KINETIC, MD, MOST, MP, PLUS, SEEN, frame, page, text, wavelength

from chb.figlib import figure

H = 2.5
REST = {"H": [1e6 * (wavelength(n, mass=MP) / SEEN[n] - 1) for n in SEEN], "D": [1e6 * (wavelength(n, mass=MD) / HEAVY[n] - 1) for n in HEAVY]}
assert [round(v, 1) for v in REST["H"]] == [9.8, 9.6, 9.0, 8.8] and [round(v, 1) for v in REST["D"]] == [13.1, 11.7, 11.1, 10.7]


@figure("q1-05-rest-that-is-left", size=(MOST, H), kind="graph",
        alt="Differences in parts in a million against n from 3 to 6. Hydrogen, full points: 9.8, 9.6, 9.0, 8.8. Deuterium, open points: 13.1, 11.7, 11.1, 10.7. All eight lie well above the line at zero.")
def rest(c):
    page(c, MOST, H)
    f = frame(c, (2.5, 6.5), (-5, 15), (1.3, 0.9, 10.4, 5.3))
    f.axes("n", r"\mathrm{computed\ minus\ measured}", "", r"\mathrm{ppm}", xticks=(3, 4, 5, 6), yticks=(-5, 0, 5, 10, 15), over=(0.25, 0.3))
    c.segment(f(2.5, 0), f(6.5, 0), color=INK, width=1.1)
    for name, col in (("H", PLUS), ("D", KINETIC)):
        for n, v in zip(SEEN, REST[name]):
            c.point(f(n, v), color=col, hollow=name == "D", r=3.0)
    text(c, *f(3.1, 8.2), "hydrogen", PLUS, "right", gap=0)
    text(c, *f(3.12, 13.6), "deuterium", KINETIC, "right", gap=0)
    text(c, *f(5.0, -2.2), "an exact theory would lie on this line", INK, gap=0)
