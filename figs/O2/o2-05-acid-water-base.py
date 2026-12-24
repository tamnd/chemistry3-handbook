"""O2, Chapter 5, fig:acy-acid-water-base. log k against the pH for two esters, from the three constants of Mabey and Mill 1978."""

from _o2_05 import np, page, words

from chb.figlib import FULL, figure

H = 3.3
CONSTANTS = {"ethyl acetate": (1.1e-4, 1.5e-10, 0.11), "phenyl acetate": (7.8e-5, 6.6e-8, 1.4)}       # kA, kN, kB


def constant(name, ph):
    a, n, b = CONSTANTS[name]
    return a * 10.0 ** -ph + n + b * 10.0 ** (ph - 14)


@figure("o2-05-acid-water-base", size=(FULL, H), aspect="auto", kind="graph",
        alt="The logarithm of the constant of hydrolysis against the pH from 0 to 14, for two esters. Both curves fall from about minus 4 at pH 0 and rise to minus 1 and 0 at "
            "pH 14. Ethyl acetate makes a V with its lowest point near pH 5.5. Phenyl acetate lies higher and has a flat floor from about pH 4 to pH 6. "
            "Dashed lines show the parts of acid, water and hydroxide for ethyl acetate.")
def curves(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.35, 9.9, 1.0, 7.9

    def at(ph, v):
        return x0 + (x1 - x0) * ph / 14, y0 + (y1 - y0) * (v + 11) / 11.5
    for v in range(-10, 1, 2):
        c.segment(at(0, v), at(14, v), color="light", width=0.5)
        words(c, x0 - 0.2, at(0, v)[1], f"${v}$", pos="left")
    for ph in range(0, 15, 2):
        c.segment((at(ph, 0)[0], y0), (at(ph, 0)[0], y0 - 0.1), width=0.6)
        words(c, at(ph, 0)[0], y0 - 0.36, str(ph))
    c.path([(x0, y0), (x1 + 0.3, y0)], width=0.6, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.2)], width=0.6, arrow="->")
    words(c, x1 + 0.45, y0, "pH", pos="right")
    words(c, x0 + 0.15, y1 + 0.18, r"$\log_{10}(k_\mathrm{h} \cdot \mathrm{s})$", pos="right")
    ph = np.linspace(0, 14, 281)
    for name, ink, dash in (("ethyl acetate", "#1D4ED8", "solid"), ("phenyl acetate", "#B45309", "dash dot")):
        c.curve([at(p, np.log10(constant(name, p))) for p in ph], color=ink, dash=dash, width=1.6)
    a, n, b = (np.log10(v) for v in CONSTANTS["ethyl acetate"])
    c.path([at(0, a), at(-(-10.7 - a), -10.7)], color="muted", dash="dashed", width=0.7)
    c.path([at(0.0, n), at(14, n)], color="muted", dash="dashed", width=0.7)
    c.path([at(-10.7 - b + 14, -10.7), at(14, b)], color="muted", dash="dashed", width=0.7)
    words(c, 10.35, 5.9, "phenyl acetate", "#B45309", "right")
    words(c, 10.35, 5.45, "flat floor: water", "muted", "right")
    words(c, 10.35, 4.2, "ethyl acetate", "#1D4ED8", "right")
    words(c, 10.35, 3.75, "a V, lowest near pH 5.5", "muted", "right")
    words(c, 10.35, 2.6, "dashed: the three parts", "muted", "right")
    words(c, 10.35, 2.15, "for ethyl acetate", "muted", "right")
    words(c, 2.6, 6.6, "acid", "muted")
    words(c, 7.3, 6.6, "hydroxide", "muted")
    p7 = at(7, np.log10(constant("ethyl acetate", 7)))
    c.point(p7, color="#1D4ED8", r=2.4)
    words(c, p7[0] + 0.25, p7[1] - 0.25, "2 years at pH 7", "#1D4ED8", "right")
