"""M3, Chapter 6, fig:jnc-heat. Electrons in pure silicon and in silicon with donors against the temperature, a model.

The pure crystal has n_i = 1e10 (T/300)^(3/2) exp(-(E_g/2k)(1/T - 1/300)). The donors, 1e16 in 1 cm3, hold their electrons with 0.045 eV.
"""

from _m3_06 import (
    BACK,
    BOND,
    ELECTRON,
    FULL,
    KB,
    OWN,
    figure,
    note,
    np,
    page,
    pl,
    say,
    tint,
)

GAP, HOLD, DONORS, SEATS = 1.12, 0.045, 1e16, 2.8e19                   # eV, eV, per cm3, per cm3 at 300 K


def own(t):
    return OWN * (t / 300) ** 1.5 * np.exp(-GAP / (2 * KB) * (1 / t - 1 / 300))


def given(t):
    k = SEATS * (t / 300) ** 1.5 / 2 * np.exp(-HOLD / (KB * t))
    return (-k + np.sqrt(k * k + 4 * k * DONORS)) / 2


def total(t):
    d = given(t)
    return d / 2 + np.sqrt(d * d / 4 + own(t) ** 2)


assert abs(own(710) / DONORS - 1) < 0.02 and given(300) / DONORS > 0.98 and own(310) / own(300) > 2


@figure("m3-06-pure-or-doped-with-heat", size=(FULL, 3.1), kind="graph",
        alt="Electrons in a cubic centimetre against temperature from 30 to 900 kelvin. The line of the pure crystal rises steeply from far below. The line with donors rises at the cold end, "
            "is flat at ten to the sixteenth from about 100 to 600 kelvin, and then joins the other line. A grey bar marks the weather from minus 10 to plus 40 degrees Celsius.")
def heat(c):
    page(c, FULL, 3.1)
    f = pl.Frame(c, (0, 900), (8, 18), box=(2.0, 1.4, 12.6, 6.8))
    a, b = f(263, 0)[0], f(313, 0)[0]
    c.polygon([(a, 1.4), (b, 1.4), (b, 6.8), (a, 6.8)], color=None, fill=tint(BOND, 0.8), layer=BACK)
    f.axes(x="", y="", xticks=[0, 200, 400, 600, 800], yticks=[8, 10, 12, 14, 16, 18], yticklabels=[rf"$10^{{{k}}}$" for k in (8, 10, 12, 14, 16, 18)])
    t = np.linspace(252, 900, 200)
    c.path([f(x, np.log10(own(x))) for x in t], color="muted", width=1.8, dash="dashed")
    t = np.linspace(22, 900, 300)
    c.path([f(x, y) for x, y in zip(t, np.log10(total(t)), strict=True) if y > 8], color=ELECTRON, width=2.2)
    say(c, f(340, 0)[0], f(0, 11)[1], "pure crystal", pos="right")
    say(c, f(330, 0)[0], f(0, 16.7)[1], r"with $10^{16}$ donors", pos="right")
    say(c, (a + b) / 2, 7.1, "the weather")
    say(c, f(75, 0)[0], f(0, 14.3)[1], "electrons back", "at their donors", pos="right")
    say(c, 7.3, 0.35, "temperature / K")
    say(c, 0.3, 7.45, "electrons in 1 cm³", pos="right")
    note(c, 12.7, 7.45, "model")
