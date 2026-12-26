"""M1, Chapter 1, fig:btl-line-of-densities. Six plastics and two liquids on one line."""

from _m1_01 import DENSITY, MARK, SALT, TAP, group, page, tint, words

from chb.figlib import FULL, figure

LOW, HIGH = 0.86, 1.44


def at(rho):
    return 0.5 + 12.2 * (rho - LOW) / (HIGH - LOW)


@figure("m1-01-line-of-densities", size=(FULL, 2.1), kind="graph",
        alt="A line of densities from 0.86 to 1.44 grams per cubic centimetre with two walls, tap water at 0.998 and salt water at 1.148. In the left room stand PP at 0.90, soft PE at 0.92 and stiff PE at 0.96. "
            "PS is a bar from 0.96 to 1.05 that goes through the first wall. In the right room stand PET at 1.38 and PVC at 1.4. The middle room is empty to the right of PS.")
def line(c):
    page(c, FULL, 2.1)
    y = 1.45
    for a, b, rho in ((LOW, TAP, 0.9), (TAP, SALT, 1.1), (SALT, HIGH, 1.4)):
        c.polygon([(at(a), y), (at(b), y), (at(b), 4.3), (at(a), 4.3)], fill=tint(group(rho), 0.9), color=None, layer=0)
        words(c, (at(a) + at(b)) / 2, 4.65, "floats in both" if rho < 1 else "only in salt water" if rho < 1.2 else "sinks in both", group(rho))
    for rho, t in ((TAP, "tap water"), (SALT, "salt water")):
        c.segment((at(rho), y), (at(rho), 4.3), color="ink", width=1.8)
        words(c, at(rho), 0.45, t)
    c.arrow((at(LOW), y), (at(HIGH) + 0.45, y), color="ink")
    for rho in (0.9, TAP, 1.1, SALT, 1.2, 1.3, 1.4):
        c.segment((at(rho), y - 0.08), (at(rho), y + 0.08), color="ink", width=0.8)
        words(c, at(rho), y - 0.4, f"{rho:.3f}" if rho in (TAP, SALT) else f"{rho:.1f}")
    for rho, high, t in ((DENSITY["PP"][0], 2.0, "PP"), (DENSITY["LDPE"][0], 2.7, "soft PE"), (0.96, 3.4, "stiff PE"), (DENSITY["PET"][0], 2.7, "PET"), (DENSITY["PVC"][0], 2.0, "PVC")):
        c.segment((at(rho), y), (at(rho), high), color=group(rho), width=0.8)
        c.circle((at(rho), high), 0.09, fill=group(rho), color=group(rho), layer=MARK)
        right = t == "PVC"
        words(c, at(rho) + (0.18 if right else -0.18), high, t, pos="right" if right else "left")
    a, b = DENSITY["PS"]
    c.segment((at(a), 2.05), (at(b), 2.05), color=group(1.05), width=4.0)
    words(c, at(b) + 0.15, 2.05, "PS", pos="right")
    words(c, at(1.3), 0.45, "g/cm³")
