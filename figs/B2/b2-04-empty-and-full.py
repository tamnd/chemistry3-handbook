"""B2, Chapter 4, fig:nad-empty-full. The real potential of NAD and NADP against the ratio of empty to full."""

from _b2_04 import ELECTRON, GREY, TENFOLD, Plot, np, page, say, volts
from chb.figlib import FULL, figure

H = 2.9


@figure("b2-04-empty-and-full", size=(FULL, H), kind="graph",
        alt="A straight line on a scale of powers of ten for empty to full, from one in a thousand to ten thousand. The potential is minus 0.320 "
            "volt at equal numbers and changes by 30.8 millivolts for each factor of ten. More negative is at the top. Three marks: NADPH, 42 full "
            "ones for each empty one, minus 0.370 volt; the mitochondrion, ten empty ones for each full one, minus 0.289 volt; the cytosol, 1000 "
            "empty ones for each full one, minus 0.228 volt.")
def draw(c):
    page(c, FULL, H)
    e0, step = -0.320, TENFOLD / 2000
    p = Plot(c, (1.75, 1.15, 12.9, 6.2), (1e-3, 1e4), (-0.19, -0.42), logx=True)
    p.upright(1, color="light", dash="solid", width=0.8)
    p.level(e0, 1e-3, 1, GREY, 0.8)
    p.axes([10.0 ** k for k in range(-3, 5)], (-0.2, -0.25, -0.3, -0.35, -0.4), "number of empty ones for each full one", r"$E$ in V", fy="{:.2f}")
    p.points((1e-3, 1e4), (e0 - 3 * step, e0 + 4 * step), ELECTRON, 1.9)
    for ratio, name, k in ((1 / 42, "NADPH", 1), (10, "NADH, mitochondrion", 1), (1000, "NADH, cytosol", 1)):
        e = e0 + step * np.log10(ratio)
        p.dots([ratio], [e], 2.8, ELECTRON)
        x, y = p.at(ratio, e)
        say(c, x + 0.1, y + 0.72, name, "right")
        say(c, x + 0.1, y + 0.32, volts(e, 3), "right", ELECTRON)
    p.text(1.3e-3, -0.331, r"$E^{\circ\prime} = -0.320$ V", "mutedtext", "right")
    say(c, 2.0, 1.45, "mostly full: gives", "right", "mutedtext")
    say(c, 12.8, 5.9, "mostly empty: takes", "left", "mutedtext")
