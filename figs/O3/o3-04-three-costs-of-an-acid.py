"""O3, Chapter 4, fig:sup-costs. Bond, electron and water for HF, HCl and HBr, each measured from HI. Computed from data/O3/three-scales."""

from _o3_04 import GREY, HALIDES, IN, OUT, UNIT, page, tint, words

from chb.figlib import FULL, figure

H = 3.2
LEFT_OVER = "#334155"


def costs(x):
    a, b = HALIDES[x], HALIDES["I"]
    bond = (a["heat_X"] - a["heat_HX"]) - (b["heat_X"] - b["heat_HX"])
    electron = -96.485 * (a["electron_affinity_eV"] - b["electron_affinity_eV"])
    left = UNIT * (a["water_pKa"] - b["water_pKa"])
    return bond, electron, left - (a["gas_gibbs"] - b["gas_gibbs"]), left


@figure("o3-04-three-costs-of-an-acid", size=(FULL, H), kind="graph",
        alt="Four groups of bars in kJ/mol, measured from hydrogen iodide. HF: bond 272, electron -33, water -159, left 77. HCl: bond 133, electron -53, water -62, left 17. HBr: "
            "bond 68, electron -29, water -35, left 3. HI: four times zero.")
def bars(c):
    page(c, FULL, H)
    at = lambda v: 3.35 + 4.1 * v / 300
    c.segment((1.2, at(0)), (13.2, at(0)), color="ink", width=0.9)
    for v in range(-200, 301, 100):
        c.segment((1.2, at(v)), (13.2, at(v)), color=tint(GREY, 0.75), width=0.5) if v else None
        words(c, 1.05, at(v), f"${v}$", "mutedtext", "left")
    kinds = (("bond", OUT), ("electron", "#6B4E8A"), ("water", IN), ("left", LEFT_OVER))
    for k, x in enumerate(("F", "Cl", "Br", "I")):
        x0 = 1.45 + 3.0 * k
        words(c, x0 + 1.25, 0.3, f"$\\mathrm{{H{x}}}$")
        for n, (v, (_, ink)) in enumerate(zip(costs(x), kinds, strict=True)):
            p = x0 + 0.65 * n
            if abs(v) > 0.5:
                c.polygon([(p, at(0)), (p + 0.55, at(0)), (p + 0.55, at(v)), (p, at(v))], fill=tint(ink, 0.35 if n < 3 else 0.1), color=ink, width=0.7)
            words(c, p + 0.275, at(v) + (0.24 if v >= -0.5 else -0.24), f"${v:.0f}$" if abs(v) > 0.5 else "$0$", ink)
    for n, (t, ink) in enumerate(kinds):
        x = 5.2 + 2.05 * n
        c.polygon([(x, 7.7), (x + 0.3, 7.7), (x + 0.3, 8.0), (x, 8.0)], fill=tint(ink, 0.35 if n < 3 else 0.1), color=ink, width=0.7)
        words(c, x + 0.42, 7.85, t, ink, "right")
    words(c, 0.2, 7.85, "kJ/mol", pos="right")
