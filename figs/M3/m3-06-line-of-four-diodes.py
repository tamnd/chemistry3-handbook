"""M3, Chapter 6, fig:jnc-line. The voltage of the first glow of four diodes (data/M3/diode-colours) against the energy of a photon."""

from _m3_06 import DIODES, FULL, MARK, RED, ev, figure, np, page, pl, say, visible

COLOURS = "real"
XS, YS = np.array([ev(nm) for _, nm, _ in DIODES]), np.array([u for *_, u in DIODES])
SHIFT = float((YS - XS).mean())
assert round(SHIFT, 2) == -0.20 and round(float(np.polyfit(XS, YS, 1)[0]), 3) == 1.007


@figure("m3-06-line-of-four-diodes", size=(FULL, 3.4), kind="graph",
        alt="The voltage of the first glow against the photon energy, both from 1.6 to 2.8. Four dots, red, orange, green and blue, lie close to a straight line with the slope 1. A second line, "
            "0.20 volt higher, shows where the voltage would be as large as the photon energy.")
def line(c):
    page(c, FULL, 3.4)
    f = pl.Frame(c, (1.8, 2.8), (1.6, 2.8), box=(1.6, 1.5, 9.6, 7.6))
    f.axes(x="", y="", xticks=[1.8, 2.0, 2.2, 2.4, 2.6, 2.8], xticklabels=["1.8", "2.0", "2.2", "2.4", "2.6", "2.8"], yticks=[1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8],
           yticklabels=["1.6", "1.8", "2.0", "2.2", "2.4", "2.6", "2.8"])
    c.path([tuple(f(1.8, 1.8)), tuple(f(2.8, 2.8))], color="muted", width=1.2, dash="dashed")
    c.path([tuple(f(1.82, 1.82 + SHIFT)), tuple(f(2.8, 2.8 + SHIFT))], color="ink", width=1.4)
    for (name, nm, u), x in zip(DIODES, XS, strict=True):
        p = f(x, u)
        c.circle(p, 0.14, color="ink", width=0.7, fill=RED if name == "red" else visible(nm), layer=MARK)
        say(c, p[0] + 0.25, p[1] - 0.25, name, pos="right")
    a, b = f(2.45, 2.45), f(2.45, 2.45 + SHIFT)
    c.path([tuple(a), tuple(b)], color="ink", width=0.9, arrow="<->")
    say(c, b[0] + 0.1, b[1] - 0.35, "0.20 V")
    say(c, f(2.8, 2.8)[0] + 0.2, f(2.8, 2.8)[1] - 0.05, "the source", "pays for all", pos="right")
    say(c, f(2.8, 2.8 + SHIFT)[0] + 0.2, f(2.8, 2.8 + SHIFT)[1] - 0.2, "the lamps, with", "the slope 1", pos="right")
    say(c, 5.6, 0.45, "energy of one photon / eV")
    say(c, 0.3, 8.25, "voltage of the first glow / V", pos="right")
