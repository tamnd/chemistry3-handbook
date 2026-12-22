"""Shared by the figures of F1, Chapter 13: the colours, the balance of the charges of two acids, and the ways to its root.

h is the concentration of H3O+ as a pure number of mol/L. The constants are those of the dataset of IUPAC (iupac2026).
Each number that the text gives is checked here or in the figure with an `assert`.
"""

import math

# The colours of the chapter. All have 4:1 or more on white.
PLUS = "#B3471B"         # plus charge, or "too high"; red-brown
MINUS = "#2F6690"        # minus charge, or "too low"; blue
ROOT = "#0F6868"         # the answer; green
FOURTH = "#5B3E8C"       # a fourth thing; violet

KW = 1e-14
C_ACETIC, KA = 0.10, 10 ** -4.76                       # mol/L, ethanoic acid (iupac2026)
C_LEMON = 0.25                                         # mol/L of citric acid in lemon juice (penniston2008)
CITRIC = (2.96, 4.38, 5.68)                            # pKa, 20 C, 0.1 mol/L of salt (iupac2026)
assert f"{KA:.2e}" == "1.74e-05"


def halve(up, lo, hi, n):
    """n halvings of the interval lo to hi. up(x) says whether the answer lies above x. Gives (lo, hi, guess, verdict)."""
    out = []
    for _ in range(n):
        m = (lo + hi) / 2
        go = up(m)
        out.append((lo, hi, m, go))
        lo, hi = (m, hi) if go else (lo, m)
    return out


# ------------------------------------------------------------------------------- ethanoic acid, one proton
def minus_acetic(h):
    return KA * C_ACETIC / (h + KA) + KW / h


def over(h):
    """The plus charge less the minus charge, in mol/L."""
    return h - minus_acetic(h)


H_ACETIC = halve(lambda h: over(h) < 0, 1e-7, 0.1, 80)[-1][2]
PH_ACETIC = -math.log10(H_ACETIC)
assert f"{H_ACETIC:.4e}" == "1.3096e-03" and round(PH_ACETIC, 3) == 2.883


# ------------------------------------------------------------------------------- citric acid, three protons
def forms(h, pk=CITRIC):
    """The shares of the four forms, from the whole acid to the ion with three charges."""
    w, out = 1.0, [1.0]
    for p in pk:
        w *= 10 ** -p / h
        out.append(w)
    total = sum(out)
    return [x / total for x in out]


def charge(h, pk=CITRIC):
    """The mean charge of one citrate, without its sign: from 0 to 3."""
    return sum(j * x for j, x in enumerate(forms(h, pk)))


def lemon_ph(per_acid, c=C_LEMON, pk=CITRIC):
    """The pH with per_acid moles of sodium for each mole of citric acid, by halving."""
    def up(p):
        h = 10 ** -p
        return h + per_acid * c > c * charge(h, pk) + KW / h
    return halve(up, 0, 14, 60)[-1][2]


SODA = (0, 0.5, 1, 1.5, 2, 2.5, 3)
LEMON = [lemon_ph(n) for n in SODA]
assert [f"{p:.2f}" for p in LEMON] == ["1.79", "2.92", "3.67", "4.37", "5.03", "5.73", "9.54"]
