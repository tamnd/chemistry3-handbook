"""Q2, Chapter 5, fig:sad-error-noise. Two parabolas with one imaginary wave each, to the same scale."""
from _q2_05 import BAD, FULL, STRUT, bead, card, figure, math, np, page

C, U, NA = 2.99792458e10, 1.66053907e-27, 6.02214076e23


def fall(wave, way, mass=1.0):
    """How far a parabola falls, in kJ/mol: wave in 1/cm, way in pm, mass in u."""
    return 0.5 * mass * U * (2 * math.pi * C * wave) ** 2 * (way * 1e-12) ** 2 * NA / 1000


@figure("q2-05-error-any-imaginary-wave", size=(FULL, 2.2), kind="graph",
        alt="Two cards with a curve of energy over a way from −50 to 50 pm. In the left card the hill of 750i falls by 25 kJ/mol on both sides. In the right card the hill of 20i is a flat line: it falls by 0.02 kJ/mol.")
def chart(c):
    page(c, FULL, 2.2)
    for i, wave in enumerate((750, 20)):
        x0 = 3.45 + 6.6 * i
        card(c, x0 - 3.1, 0.2, x0 + 3.1, 5.4, color="muted")
        if i == 0:
            c.segment((x0 - 2.25, 4.1), (x0 + 2.75, 4.1), color="muted", width=0.8, dash="dashed")
        t = np.linspace(-50, 50, 101)
        c.path([(x0 + 0.045 * s, 4.1 - 0.105 * fall(wave, s)) for s in t], color=BAD, width=2.6)
        bead(c, (x0, 4.1 + 0.24), 0.2)
        c.text((x0, 5.0), STRUT + f"{wave}i", gap=0, color=BAD)
        low = 4.1 - 0.105 * fall(wave, 50)
        if i == 0:
            c.arrow((x0 + 2.55, 4.1), (x0 + 2.55, low), color="ink", width=1.2)
            c.text((x0, 2.2), STRUT + "falls by 25 kJ/mol", gap=0)
        else:
            c.text((x0, 3.45), STRUT + "falls by 0.02 kJ/mol", gap=0)
        c.segment((x0 - 2.25, 1.15), (x0 + 2.25, 1.15), color="muted", width=0.9)
        for s in (-50, 0, 50):
            c.segment((x0 + 0.045 * s, 1.15), (x0 + 0.045 * s, 1.05), color="muted", width=0.9)
            c.text((x0 + 0.045 * s, 0.7), STRUT + str(s).replace("-", "−") + (" pm" if s == 50 else ""), gap=0, color="muted")
    assert round(fall(750, 50), 1) == 24.9 and round(fall(20, 50), 4) == 0.0177
