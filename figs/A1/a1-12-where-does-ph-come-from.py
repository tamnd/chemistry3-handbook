"""A1, Chapter 12, fig:elc-chain. The chain of a pH, from a cell without a plug to the glass on the table."""

from _a1_12 import GREY, RIGHT, SEA, STRUT, W, beaker, bottle, box, meter, page, probe, wire

from chb.figlib import FULL, figure


@figure("a1-12-where-does-ph-come-from", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="Four boxes in a chain: a cell with a hydrogen electrode and a silver electrode in one solution, repeated to 0.02 mV; a certificate with an uncertainty of 0.010; a bottle of buffer 6.86; a "
            "meter with a sample. An agreed formula goes into the certificate from below. A wedge under the chain grows from left to right.")
def chain(c):
    page(c, FULL, 2.6)
    w, gap = 2.85, 0.65
    xs = [0.05 + k * (w + gap) for k in range(4)]
    for x, head in zip(xs, ("a cell without a plug", "a certificate", "a bottle", "your glass"), strict=True):
        box(c, x, 2.6, x + w, 5.75, "ink")
        c.text((x + w / 2, 6.15), STRUT + head)
    for x in xs[1:]:
        c.arrow((x - gap + 0.06, 4.3), (x - 0.06, 4.3), color="ink", width=1.4)
    m = xs[0] + w / 2
    beaker(c, m, 2.95, 2.0, 1.9, 0.75, SEA)
    c.segment((m - 0.5, 5.35), (m - 0.5, 3.75), color="ink", width=1.0)
    c.polygon([(m - 0.68, 3.25), (m - 0.32, 3.25), (m - 0.32, 3.8), (m - 0.68, 3.8)], fill="#374151", color="ink", width=0.7)
    for x, y in ((-0.82, 3.35), (-0.18, 3.55), (-0.8, 3.75), (-0.22, 4.0), (-0.75, 4.1)):
        c.circle((m + x, y), 0.055, n=14, fill="white", color=GREY, width=0.6)
    wire(c, m + 0.5, 5.35, 3.25, 4.0)
    c.text((m - 0.5, 5.5), r"$\mathrm{H_2}$", size="footnotesize")
    c.text((m + 0.5, 5.5), "Ag", size="footnotesize")
    m = xs[1] + w / 2
    c.polygon([(m - 0.95, 2.9), (m + 0.95, 2.9), (m + 0.95, 5.4), (m - 0.95, 5.4)], fill="white", color="ink", width=0.9)
    for k in range(3):
        c.segment((m - 0.7, 5.1 - 0.22 * k), (m + 0.7, 5.1 - 0.22 * k), color=GREY, width=0.6)
    c.text((m, 4.05), "6.864")
    c.text((m, 3.45), r"$\pm\,0.010$")
    bottle(c, xs[2] + w / 2, 3.0, "6.86", 1.3, 2.2)
    m = xs[3] + w / 2
    beaker(c, m, 2.9, 1.5, 1.35, 0.75, "#D9B300")
    probe(c, m - 0.3, 4.55, 3.05, 0.1)
    c.path([(m - 0.3, 4.55), (m - 0.3, 4.8)], color="ink", width=0.9)
    meter(c, m, 5.15, "pH 5.40", 1.95, 0.72)
    box(c, xs[1] - 0.35, 1.5, xs[1] + w + 0.35, 2.12, RIGHT)
    c.text((xs[1] + w / 2, 1.81), STRUT + "a formula by agreement", color=RIGHT)
    c.arrow((xs[1] + w / 2, 2.14), (xs[1] + w / 2, 2.56), color=RIGHT, width=1.3)
    c.polygon([(0.1, 0.62), (W - 0.1, 0.35), (W - 0.1, 1.05), (0.1, 0.78)], fill="#F3D2D8", color="#BE123C", width=0.8)
    c.text((xs[0] + w / 2, 1.2), STRUT + "0.001 in the pH")
    c.text((xs[3] + w / 2, 1.38), STRUT + "more than 0.010")
    c.text((W / 2, 0.7), STRUT + "the possible error grows", color="#BE123C")
