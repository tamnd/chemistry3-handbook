"""Q2, Chapter 6, fig:ens-too-high. The three waves of water: the band, the curvature behind it, and the curvature that two methods find."""

from _q2_06 import FULL, GREY, HF, HYBRID, MEASURED, SMALL, figure, filled, page, ring, words
from _q2_06_runs import gas

H = 3.1
BANDS, CURVES = (1595, 3657, 3756), (1649, 3832, 3943)               # cccbdbfundamentals2022 and cccbdb2022
HYB, FOCK = gas("water", "B3LYP")["waves"], gas("water", "HF")["waves"]


@figure("q2-06-too-high-and-why", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    for i, name in enumerate(("bend", "stretch in step", "stretch against")):
        y = 5.9 - 1.75 * i
        low = BANDS[i]
        x = lambda w: 3.4 + (w - low) * 0.0165                         # noqa: E731, B023
        c.segment((3.2, y), (12.9, y), color=GREY, width=0.6)
        for d in range(0, 501, 100):
            c.segment((x(low + d), y - 0.06), (x(low + d), y + 0.06), color=GREY, width=0.6)
        words(c, 0.2, y, name, pos="right")
        filled(c, (x(low), y))
        c.circle((x(CURVES[i]), y), 0.1, color=MEASURED, width=1.4, fill="white")
        ring(c, (x(HYB[i]), y), color=HYBRID)
        ring(c, (x(FOCK[i]), y), color=HF)
        words(c, x(low), y + 0.36, str(low), size=SMALL)
        words(c, x(CURVES[i]), y - 0.38, str(CURVES[i]), size=SMALL)
        words(c, x(HYB[i]), y + 0.36, f"{HYB[i]:.0f}", size=SMALL, color=HYBRID)
        words(c, x(FOCK[i]), y + 0.36, f"{FOCK[i]:.0f}", size=SMALL, color=HF)
    for px, s, color in ((0.4, "band", MEASURED), (2.6, "curvature behind the band", MEASURED), (7.7, "B3LYP", HYBRID), (10.2, "Hartree-Fock", HF)):
        filled(c, (px, 1.05)) if s == "band" else ring(c, (px, 1.05), color=color)
        words(c, px + 0.2, 1.05, s, pos="right", size=SMALL, color=color)
    words(c, 6.73, 0.4, r"cm$^{-1}$; a mark on the lines stands at each 100 above the band; both methods with def2-TZVP", size=SMALL, color=GREY)
