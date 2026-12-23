"""O2, Chapter 3, fig:imi-less-energy. The three waves as steps of energy for one mole of particles of light."""

from _o2_03 import FULL, IN, OUT, energy, figure, lines, page, words

H = 2.7
PER = 4.6 / 330                                         # cm for 1 kJ/mol


@figure("o2-03-less-energy-longer-wave", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three arrows up from one line. The first is 315 kilojoules per mole high: 380 nanometres, no proton. The second is 272: 440 nanometres, "
            "with a proton in solution. The third is 240: 498 nanometres, in the pocket. A bracket between the first and the second says 43, the "
            "proton. A bracket between the second and the third says 32, the pocket.")
def less_energy(c):
    page(c, FULL, H)
    y0 = 1.25
    c.segment((0.7, y0), (12.4, y0), color="ink", width=1.4)
    xs = (2.2, 6.2, 10.2)
    tops = []
    for x, nm, colour, t in zip(xs, (380, 440, 498), (OUT, IN, "accent"), ("no proton", "proton, in solution", "proton, in the pocket"), strict=True):
        e = energy(nm)
        y = y0 + PER * e
        tops.append((e, y))
        c.segment((x - 0.8, y), (x + 0.8, y), color="ink", width=1.4)
        c.arrow((x, y0), (x, y - 0.03), color=colour, width=2.0)
        words(c, x + 0.2, y0 + 1.6, f"{e:.0f} kJ/mol", colour, "right")
        words(c, x + 0.2, y0 + 1.15, f"{nm} nm", colour, "right")
        words(c, x, 0.8, t)
    words(c, 0.7, 0.3, "ground state below, excited state above", "muted", "right")
    for k, (n, t) in enumerate(((43, "the proton"), (32, "the pocket"))):
        (e1, a), (e2, b) = tops[k], tops[k + 1]
        assert round(e1 - e2) == n
        x = xs[k] + 2.2
        c.segment((xs[k] + 0.8, a), (x + 0.12, a), color="muted", width=0.6, dash="dashed")
        c.segment((x - 0.12, b), (xs[k + 1] - 0.8, b), color="muted", width=0.6, dash="dashed")
        c.segment((x, a), (x, b), color="muted", width=1.2)
        lines(c, x + 0.15, max((a + b) / 2, b + 0.33) + 0.05, (f"{n}", t), "ink", "right")
