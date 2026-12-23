"""O1, Chapter 8, fig:sub-not-the-same. Eight partners in two orders: as nucleophiles, and as bases by the acid that they make."""

from _o1_08 import IN, OUT, page, tint, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure

# The order as nucleophiles, slow to fast, and the pKa of the acid. Iodide: the table of the same page of LibreTexts, the others Table A of the volume
RANK = (("H_2O", PKA["oxonium"][0]), ("CH_3CO_2^-", PKA["ethanoic acid"][0]), ("NH_3", PKA["ammonium"][0]), ("Cl^-", PKA["hydrogen chloride"][0]),
        ("HO^-", PKA["water"][0]), ("CH_3O^-", PKA["methanol"][0]), ("I^-", -9.0), ("CN^-", PKA["hydrogen cyanide"][0]))
SAY = {"H_2O": "0", "CH_3CO_2^-": "4.76", "NH_3": "9.25", "Cl^-": "-7", "HO^-": "14.00", "CH_3O^-": "15.5", "I^-": "-9", "CN^-": "9.31"}
assert all(abs(float(SAY[n]) - v) < 1e-9 for n, v in RANK)
COLOUR = {"I^-": IN, "HO^-": OUT}


@figure("o1-08-not-the-same-as-base", size=(FULL, 2.9), kind="graph",
        alt="Two columns with the same eight partners, joined by lines. Left, by the rate with bromomethane, from the top: cyanide, iodide, methoxide, hydroxide, chloride, ammonia, "
            "ethanoate, water. Right, by the pKa of the acid that they make: methoxide 15.5, hydroxide 14.00, cyanide 9.31, ammonia 9.25, ethanoate 4.76, "
            "water 0, chloride minus 7, iodide minus 9. The line of iodide falls from the second place to the last.")
def not_the_same(c):
    page(c, FULL, 2.9)
    xl, xr, dy = 4.2, 8.9, 0.72
    base = sorted(RANK, key=lambda r: r[1])
    for k, (name, _) in enumerate(RANK):
        j = [n for n, _ in base].index(name)
        y, z = 0.55 + dy * k, 0.55 + dy * j
        colour = COLOUR.get(name, "muted")
        c.segment((xl, y), (xr, z), color=colour if name in COLOUR else tint("ink", 0.6), width=2.0 if name in COLOUR else 1.0)
        for x, h, side in ((xl, y, "left"), (xr, z, "right")):
            c.circle((x, h), 0.08, fill=colour, color=None)
            c.label((x + (-0.2 if side == "left" else 0.2), h), r"\mathrm{%s}" % name, pos=side, color=colour if name in COLOUR else "ink")
        c.text((xr + 2.6, z), "$%s$" % SAY[name], pos="left")
    words(c, xl, 6.35, "as nucleophiles", "ink")
    words(c, xr, 6.35, "as bases", "ink")
    words(c, xr + 2.75, 6.35, r"$\mathrm{p}K_\mathrm{a}$ of the acid", "mutedtext")
    for x, a, b in ((1.7, "slow", "fast"),):
        c.path([(x, 0.6), (x, 5.5)], color="ink", width=0.8, arrow="->")
        words(c, x - 0.15, 0.6, a, "mutedtext", "left")
        words(c, x - 0.15, 5.45, b, "mutedtext", "left")
