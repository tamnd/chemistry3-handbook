"""S15, Chapter 9, fig:mlr-what-is-in-sea-salt. The ions of 100 g of sea salt, from the reference composition."""

from _s15 import MARK, page
from _s15_09 import DOT, rows_of, words

from chb.figlib import FULL, figure, tint

PART = {r["solute"]: 100 * float(r["mass_fraction"]) for r in rows_of("P2/sea-water-reference/extract/composition.csv")}
SHOWN = [("Cl-", r"\mathrm{Cl^-}", "chloride"), ("Na+", r"\mathrm{Na^+}", "sodium"), ("SO4^2-", r"\mathrm{SO_4^{2-}}", "sulfate"),
         ("Mg^2+", r"\mathrm{Mg^{2+}}", "magnesium"), ("Ca^2+", r"\mathrm{Ca^{2+}}", "calcium"), ("K+", r"\mathrm{K^+}", "potassium")]
REST = 100 - sum(PART[k] for k, _, _ in SHOWN)
assert abs(sum(PART.values()) - 100) < 0.01
assert PART["Cl-"] + PART["Na+"] > 85


@figure("s15-09-what-is-in-sea-salt", size=(FULL, 2.5), kind="graph",
        alt="Bars for the ions in 100 g of sea salt, in grams: " + ", ".join(f"{n} {PART[k]:.1f}" for k, _, n in SHOWN) + f", and all the others together {REST:.1f}.")
def f(c):
    page(c, FULL, 2.5)
    k = 7.6 / 60
    for i, (key, sign, name) in enumerate([*SHOWN, (None, None, "all the others")]):
        y, g = 5.65 - 0.8 * i, PART[key] if key else REST
        if sign:
            c.label((0.85, y), sign, pos="center")
        words(c, 1.65, y, name, pos="right", gap=0)
        c.rounded_rect(4.3, y - 0.24, 4.3 + k * g, y + 0.24, 0.01, width=0.8, fill=tint(DOT if i < 2 else MARK, 0.5))
        words(c, 4.45 + k * g, y, f"{g:.1f} g", pos="right", gap=0)
    c.segment((4.3, 0.45), (4.3, 6.05), width=1.0)
