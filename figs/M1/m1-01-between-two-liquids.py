"""M1, Chapter 1, fig:btl-between-two-liquids. Two observations cut a range out of the line of densities."""

from _m1_01 import SALT, TAP, TWO, page, tint, words

from chb.figlib import FULL, figure

LOW, HIGH = 0.85, 1.30


def at(rho):
    return 4.6 + 8.2 * (rho - LOW) / (HIGH - LOW)


@figure("m1-01-between-two-liquids", size=(FULL, 1.95), kind="graph",
        alt="Three bars over one axis of density from 0.85 to 1.30 grams per cubic centimetre. It sinks in tap water: the part right of 0.998 is left. It floats in salt water: the part left of 1.148 is left. Both together leave the part from 0.998 to 1.148.")
def cut(c):
    page(c, FULL, 1.95)
    for y, a, b, t in ((4.2, TAP, HIGH, "it sinks in tap water"), (3.3, LOW, SALT, "it floats in salt water"), (2.2, TAP, SALT, "both together")):
        c.polygon([(at(LOW), y - 0.24), (at(HIGH), y - 0.24), (at(HIGH), y + 0.24), (at(LOW), y + 0.24)], color="muted", width=0.6)
        c.polygon([(at(a), y - 0.24), (at(b), y - 0.24), (at(b), y + 0.24), (at(a), y + 0.24)], fill=tint(TWO, 0.3 if y < 3 else 0.7), color=TWO, width=0.9)
        words(c, 4.35, y, t, pos="left")
    for rho in (TAP, SALT):
        c.segment((at(rho), 1.35), (at(rho), 4.65), color="ink", width=1.0, dash="dashed")
    c.arrow((at(LOW), 1.35), (at(HIGH) + 0.3, 1.35), color="ink")
    for rho in (0.9, TAP, SALT, 1.3):
        c.segment((at(rho), 1.27), (at(rho), 1.43), color="ink", width=0.8)
        words(c, at(rho), 0.95, f"{rho:.3f}" if rho in (TAP, SALT) else f"{rho:.1f}")
    words(c, at(1.075), 0.35, "density in g/cm³")
