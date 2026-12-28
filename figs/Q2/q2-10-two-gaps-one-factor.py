"""Q2, Chapter 10, fig:irn-two-gaps. Hydrogen chloride: the band, the true curvature and two methods on one scale."""

from _q2_10 import EXACT, FULL, HF, HYBRID, MEASURED, SMALL, arrow, lines, page, words

from chb.figlib import figure


@figure("q2-10-two-gaps-one-factor", size=(FULL, 2.3), kind="graph",
        alt="A scale from 2850 to 3200 wavenumbers. The measured band of hydrogen chloride stands at 2886 and the wave of the true curvature at 2991; the gap of "
            "105 comes from the valley that is no bowl. B3LYP stands between them at 2935, and Hartree-Fock far to the right at 3186.")
def fig(c):
    page(c, FULL, 2.3)
    hf, b3 = (lines("hydrogen-chloride", (m, "6-31g*"))[0][0] for m in ("HF", "B3LYP"))

    def x(v):
        return 1.0 + 12.0 * (v - 2850) / 350
    c.segment((1.0, 1.35), (13.0, 1.35), width=0.9)
    for t in range(2850, 3201, 50):
        c.segment((x(t), 1.35), (x(t), 1.25), width=0.8)
        words(c, x(t), 0.98, str(t), size=SMALL)
    words(c, 7.0, 0.4, "wavenumber / cm$^{-1}$")
    for v, hue, name, y in ((2886, MEASURED, "band", 4.6), (2991, MEASURED, "true curvature", 4.6), (hf, HF, "HF", 3.2), (b3, HYBRID, "B3LYP", 1.8)):
        c.segment((x(v), 1.35), (x(v), y), color=hue, width=2.0, dash="dashed" if name == "true curvature" else "solid")
        words(c, x(v), y + 0.28, f"{name}, {v:.0f}", color=hue)
    arrow(c, (x(2991) - 0.06, 3.9), (x(2886) + 0.06, 3.9), color=EXACT)
    words(c, x(2938), 4.2, "no bowl", color=EXACT, size=SMALL)
    arrow(c, (x(hf) - 0.06, 2.5), (x(2991) + 0.06, 2.5), color=HF)
    words(c, x((hf + 2991) / 2), 2.8, "the method", color=HF, size=SMALL)
