"""O1, Chapter 3, fig:whe-ladder-of-twenty. Twenty acids of the volume on one scale, with the atom that holds the pair."""

from _o1_03 import page, tint, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure

COLOURS = "real"
H = 3.6
COLOUR = {"Cl": "#15803D", "O": "#BE123C", "S": "#B45309", "N": "#1D4ED8", "C": "#111827"}
ROWS = [("hydrogen chloride", r"$\mathrm{HCl}$", "Cl"), ("trichloroethanoic acid", r"$\mathrm{CCl_3COOH}$", "O"),
        ("chloroethanoic acid", r"$\mathrm{CH_2ClCOOH}$", "O"), ("anilinium", r"$\mathrm{C_6H_5NH_3^+}$", "N"),
        ("ethanoic acid", r"$\mathrm{CH_3COOH}$", "O"), ("carbon dioxide in water", r"$\mathrm{CO_2 + H_2O}$", "O"),
        ("benzenethiol", r"$\mathrm{C_6H_5SH}$", "S"), ("4-nitrophenol", r"$\mathrm{O_2NC_6H_4OH}$", "O"), ("ammonium", r"$\mathrm{NH_4^+}$", "N"),
        ("hydrogen cyanide", r"$\mathrm{HCN}$", "C"), ("phenol", r"$\mathrm{C_6H_5OH}$", "O"), ("ethanethiol", r"$\mathrm{CH_3CH_2SH}$", "S"),
        ("methylammonium", r"$\mathrm{CH_3NH_3^+}$", "N"), ("water", r"$\mathrm{H_2O}$", "O"), ("ethanol", r"$\mathrm{CH_3CH_2OH}$", "O"),
        ("propan-2-one", r"$\mathrm{CH_3COCH_3}$", "C"), ("ethyne", r"$\mathrm{HCCH}$", "C"), ("ammonia", r"$\mathrm{NH_3}$", "N"),
        ("ethene", r"$\mathrm{CH_2CH_2}$", "C"), ("methane", r"$\mathrm{CH_4}$", "C")]
V = [PKA[n][0] for n, _, _ in ROWS]
assert V == sorted(V) and len(ROWS) == 20 and V[-1] - V[0] == 67


@figure("o1-03-ladder-of-twenty", size=(FULL, H), kind="graph",
        alt="Twenty acids from top to bottom with a dot on a scale from -10 to 60. " + ", ".join(f"{n} {v:g}" for (n, _, _), v in zip(ROWS, V, strict=True)) +
            ". The letter at each dot is the atom that keeps the pair. The last five dots are hollow or far to the right.")
def ladder(c):
    page(c, FULL, H)
    def at(v):
        return 6.0 + (v + 10) * 0.098
    top, step = 8.75, 0.402
    for v in range(-10, 61, 10):
        c.segment((at(v), 0.72), (at(v), top + 0.15), color="light", width=0.7)
        words(c, at(v), 0.4, f"${v}$", "mutedtext")
    for k, ((name, f, atom), v) in enumerate(zip(ROWS, V, strict=True)):
        y, col = top - k * step, COLOUR[atom]
        if k % 2:
            c.polygon([(0.1, y - step / 2), (at(60) + 0.6, y - step / 2), (at(60) + 0.6, y + step / 2), (0.1, y + step / 2)], fill=tint("#111827", 0.96), color=None)
        words(c, 0.2, y, name + (" ion" if name.endswith("ium") else ""), "ink", "right", size="footnotesize")
        words(c, 5.85, y, f, "mutedtext", "left", size="footnotesize")
        far = v > 19
        c.circle((at(v), y), 0.105, fill="white" if far else col, color=col, width=1.1)
        words(c, at(v) + 0.2, y, atom, col, "right", size="footnotesize")
