"""P4, Chapter 7, fig:hit-area-to-constant. A disc, a tube, and the same tube for one mole: from an area to a rate constant."""

from _p4_07 import FULL, INK, MODEL, NA, ONE, SIGMA, SPEED, area, bar, label, math, np, page, tint

from chb.figlib import figure

H = 2.1
VR = math.sqrt(2) * SPEED
assert (f"{SIGMA * 1e-14 * VR * 100:.1e}", f"{SIGMA * 1e-18 * VR * NA * 1e3:.1e}") == ("2.9e-10", "1.7e+11")


@figure("p4-07-from-area-to-constant", size=(FULL, H), kind="drawing",
        alt="Three steps. A disc has an area of 0.43 square nanometres. Times the relative speed it becomes a tube, the space that one molecule sweeps in a "
            "second, 2.9 times ten to the minus 10 cubic centimetres. Times the Avogadro constant it becomes 1.7 times ten to the 11 litres per mole and "
            "second.")
def from_area_to_constant(c):
    page(c, FULL, H)
    y = 3.05
    c.circle((1.45, y), 0.75, n=60, color=ONE, width=1.0, fill=tint(ONE, 0.75))
    c.arrow((1.45, y), (2.2, y), color=INK, width=0.8)
    label(c, 1.8, y + 0.22, r"$d$", INK, "center")
    label(c, 1.45, 1.75, "an area", INK, "center")
    label(c, 1.45, 1.2, r"$\sigma$", ONE, "center", size="")
    label(c, 1.45, 0.6, r"0.43 nm$^2$", "muted", "center")
    x0, x1, r, e = 4.7, 7.8, 0.75, 0.25
    ring = [(x0 + e * math.cos(a), y + r * math.sin(a)) for a in np.linspace(math.pi / 2, 3 * math.pi / 2, 30)]
    end = [(x1 + e * math.cos(a), y + r * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 30)]
    c.path([*ring, *end], closed=True, color=ONE, width=1.0, fill=tint(ONE, 0.85))
    c.path([(x1 + e * math.cos(a), y + r * math.sin(a)) for a in np.linspace(math.pi / 2, 3 * math.pi / 2, 30)], color=ONE, width=0.8, dash="dashed")
    c.arrow((x0, y), (x1, y), color=INK, width=1.0)
    label(c, (x0 + x1) / 2, y + 0.25, r"$\bar v_\mathrm{r}\times1$ s", INK, "center")
    label(c, 6.25, 1.75, "a volume per second, for one", INK, "center")
    label(c, 6.25, 1.2, r"$\sigma\,\bar v_\mathrm{r}$", ONE, "center", size="")
    label(c, 6.25, 0.6, r"$2.9\times10^{-10}$ cm$^3$/s", "muted", "center")
    for i in range(3):
        for j in range(3):
            u, v = 10.6 + 0.8 * i, y + 0.55 - 0.55 * j
            c.rounded_rect(u - 0.33, v - 0.15, u + 0.33, v + 0.15, 0.14, color=ONE, width=0.6, fill=tint(ONE, 0.85))
    label(c, 11.4, 1.75, "a volume per second, for a mole", INK, "center")
    label(c, 11.4, 1.2, r"$k_\mathrm{all}=\sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}$", ONE, "center", size="")
    label(c, 11.4, 0.6, r"$1.7\times10^{11}$ L/(mol s)", "muted", "center")
    for a, b, w in ((2.7, 4.1, "speed"), (8.35, 9.85, r"$N_\mathrm{A}$")):
        c.arrow((a, y), (b, y), color=MODEL, width=1.3)
        label(c, (a + b) / 2, y, "times", MODEL, "above", 4)
        label(c, (a + b) / 2, y, w, MODEL, "below", 5)
