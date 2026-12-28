"""B2, Chapter 4, fig:nad-ladder. The ladder of potentials at pH 7, to scale, with the most negative pair at the top."""

from _b2_04 import ELECTRON, LADDER, SMALL, Scale, lines, page, say, volts
from chb.figlib import FULL, figure

H = 3.6


@figure("b2-04-ladder", size=(FULL, H), kind="graph",
        alt="An upright scale from minus 0.6 volt at the top to plus 0.9 volt at the bottom. Twelve pairs stand at their potentials, each with its "
            "empty form at the left and its full form at the right: acetate at the top, then hydrogen, NAD and NADP together, FAD, lactate, malate, "
            "succinate, ubiquinone, cytochrome c, hydrogen peroxide, and oxygen at the bottom. A blue arrow falls from NADH to oxygen, 1.14 volts.")
def draw(c):
    page(c, FULL, H)
    s = Scale(0.6, 8.3, -0.6, 0.9)
    c.arrow((1.0, 8.45), (1.0, 0.3), color="muted", width=0.9)
    for k in range(-6, 10, 3):
        c.segment((0.92, s(k / 10)), (1.08, s(k / 10)), color="muted", width=0.8)
        say(c, 0.84, s(k / 10), volts(k / 10, 1).replace(" V", "") if k else "0", "left", "mutedtext", SMALL)
    say(c, 0.3, 8.85, r"$E^{\circ\prime}$ at pH 7", "right", "mutedtext")
    say(c, 5.75, 8.85, "empty form", "left", "mutedtext")
    say(c, 8.05, 8.85, "full form", "right", "mutedtext")
    rows = [("acetate", "acetaldehyde", "acetate / acetaldehyde", 0), (r"$\mathrm{H^+}$", r"$\mathrm{H_2}$", "H+ / H2", 0.05),
            (r"$\mathrm{NAD^+}$, $\mathrm{NADP^+}$", "NADH, NADPH", "NAD+ / NADH", 0.06), ("FAD", r"$\mathrm{FADH_2}$ (an example)", "FAD / FADH2", 0.2),
            ("pyruvate", "lactate", "pyruvate / lactate", -0.05), ("oxaloacetate", "malate", "oxaloacetate / malate", -0.36),
            ("fumarate", "succinate", "fumarate / succinate", 0.1), ("ubiquinone", "ubiquinol", "ubiquinone / QH2", -0.12),
            (r"cytochrome c, $\mathrm{Fe^{3+}}$", r"$\mathrm{Fe^{2+}}$", "cytochrome c", 0.1), (r"$\mathrm{O_2}$", r"$\mathrm{H_2O_2}$", "O2 / H2O2", -0.12),
            (r"$\mathrm{O_2}$", r"$\mathrm{H_2O}$", "O2 / H2O", 0)]
    for a, b, key, up in rows:
        e, n = LADDER[key]
        y = s(e)
        c.segment((6.2, y), (7.6, y), color=ELECTRON, width=2.4 if n > 1 else 1.4)
        for x, q in ((6.2, 5.85), (7.6, 7.95)):
            if up:
                c.segment((x, y), (q, y + up), color="light", width=0.7)
        say(c, 5.75, y + up, a, "left")
        say(c, 8.05, y + up, b, "right")
        say(c, 2.75, y + up, volts(e), "left", "mutedtext", SMALL)
    top, end = s(-0.32), s(0.82)
    c.arrow((11.5, top), (11.5, end + 0.04), color=ELECTRON, width=1.6)
    c.segment((10.4, top + 0.06), (11.6, top), color="light", width=0.7)
    c.segment((9.0, end), (11.6, end), color="light", width=0.7)
    lines(c, 11.65, (top + end) / 2 + 0.2, ("1.14 V", "to fall"), "right", ELECTRON)
