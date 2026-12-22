"""The three cobalt salts of F4, Chapter 4: their colours, their ligands, and the masses of silver chloride."""

from _f4_complex import page, tint

COLOURS = "real"

# the ammonia molecules for one cobalt, a word and a colour near to the one of the salt, the ligands, the chlorides outside
SALTS = [(6, "orange", "#E07B12", ["NH3"] * 6, 3),
         (5, "purple", "#A21B5B", ["Cl"] + ["NH3"] * 5, 2),
         (4, "green", "#2F8F4E", ["Cl", "Cl"] + ["NH3"] * 4, 1)]
FORMULA = [r"\mathrm{[Co(NH_3)_6]Cl_3}", r"\mathrm{[CoCl(NH_3)_5]Cl_2}", r"\mathrm{[CoCl_2(NH_3)_4]Cl}"]
CO, N, H, CL, AG = 58.933194, 14.007, 1.008, 35.45, 107.8682
MOLAR = [CO + n * (N + 3 * H) + 3 * CL for n, *_ in SALTS]
AGCL = AG + CL
MASS = [out * AGCL / m for m, (*_, out) in zip(MOLAR, SALTS, strict=True)]        # g from 1.00 g of the salt
ALL = [3 * AGCL / m for m in MOLAR]
assert [round(m, 3) for m in MOLAR] == [267.469, 250.438, 233.407]
assert [f"{m:.3g}" for m in MASS] == ["1.61", "1.14", "0.614"]

__all__ = ["AGCL", "ALL", "FORMULA", "MASS", "MOLAR", "SALTS", "page", "tint"]
