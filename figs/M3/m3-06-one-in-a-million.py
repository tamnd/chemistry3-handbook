"""M3, Chapter 6, fig:jnc-one-in-a-million. Electrons in silicon at 300 K against the share of donors, both axes in powers of ten."""

from _m3_06 import (
    ANTI,
    ELECTRON,
    FULL,
    MARK,
    N_SI,
    OWN,
    figure,
    note,
    np,
    page,
    pl,
    say,
)


def electrons(share):
    d = share * N_SI
    return d / 2 + np.sqrt(d * d / 4 + OWN * OWN)


assert abs(electrons(1e-6) / 4.99e16 - 1) < 1e-6


@figure("m3-06-one-in-a-million", size=(FULL, 3.0), kind="graph",
        alt="The electrons in a cubic centimetre, from ten to the ninth to ten to the twentieth, against the share of donors, from ten to the minus fifteenth to ten to the minus third. The "
            "curve is flat at ten to the tenth on the left and then rises as a straight line. A dot marks one in a million, with five times ten to the sixteenth electrons.")
def curve(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (-15, -3), (9, 20), box=(2.0, 1.4, 12.6, 6.6))
    ticks = [-15, -12, -9, -6, -3]
    f.axes(x="", y="", xticks=ticks, xticklabels=[rf"$10^{{{k}}}$" for k in ticks], yticks=[10, 12, 14, 16, 18, 20], yticklabels=[rf"$10^{{{k}}}$" for k in (10, 12, 14, 16, 18, 20)])
    xs = np.linspace(-15, -3, 240)
    c.path([f(x, np.log10(electrons(10**x))) for x in xs], color=ELECTRON, width=2.0)
    p = f(-6, np.log10(electrons(1e-6)))
    c.segment(f(-6, 9), p, color="muted", width=0.8, dash="dashed")
    c.circle(p, 0.11, color=ANTI, width=1, fill=ANTI, layer=MARK)
    say(c, p[0] - 0.25, p[1] + 0.35, "one in a million:", r"$5 \times 10^{16}$ electrons", pos="left")
    say(c, f(-14.7, 0)[0], f(0, 11.8)[1], "the crystal's", "own number", pos="right")
    say(c, f(-5.7, 0)[0], f(0, 14.6)[1], "each donor", "gives one", pos="right")
    say(c, 7.3, 0.35, "share of the atoms that are donors")
    say(c, 0.3, 7.25, "electrons in 1 cm³", pos="right")
    note(c, 12.7, 7.25, "model")
