"""F3, Chapter 13, fig:con-why-one-isotope. What is known of the molar mass of ordinary silicon and of silicon-28."""

from _f3_13 import FIRST, FIXED, READ, tint

from chb.figlib import FULL, figure

M, U = FIRST["molar_mass"]
LOW, HIGH = 28.084, 28.086                    # g/mol, the interval of the standard atomic weight
assert f"{U / M * 1e9:.1f}" == "1.5" and f"{(HIGH - LOW) / 2 / 28.085 * 1e6:.0f}" == "36"


@figure("f3-13-why-one-isotope", size=(FULL, 1.8), kind="graph",
        alt="An axis of molar mass from 27.96 to 28.10 grams per mole. Silicon-28 is a thin line at 27.977. Ordinary silicon is a narrow band "
            "from 28.084 to 28.086. Below the line stands its uncertainty, 1.5 parts in a thousand million; below the band, 36 parts in a million.")
def why_one_isotope(c):
    def x(m):
        return (m - 27.955) * 88

    c.segment((0, 0), (13.2, 0), width=0.8)
    for k in range(8):
        m = 27.96 + 0.02 * k
        c.segment((x(m), 0), (x(m), -0.1), width=0.6)
        c.label((x(m), -0.1), f"{m:.2f}", pos="below", size="footnotesize", tick=True)
    c.text((6.6, -0.95), "molar mass of silicon, g/mol", pos="center")
    c.segment((x(M), 0), (x(M), 1.5), color=READ, width=1.0)
    c.polygon([(x(LOW), 0), (x(HIGH), 0), (x(HIGH), 1.5), (x(LOW), 1.5)], fill=tint(FIXED, 0.5), color=FIXED, width=0.6)
    for at, name, words, colour in ((x(M), "silicon-28 of the ball", "known to 1.5 parts in a thousand million", READ),
                                    (x(28.085), "ordinary silicon", "known to 36 parts in a million", FIXED)):
        at = max(3.0, min(at, 11.0))
        c.text((at, 2.55), name, pos="center", color=colour)
        c.text((at, 2.05), words, pos="center")
