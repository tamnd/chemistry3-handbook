"""O3, Chapter 4, fig:sup-answer-missing. The cycle of hydrogen chloride with all its numbers."""

from _o3_04 import HALIDES, hydrogen_chloride

from chb.figlib import FULL, figure


@figure("o3-04-answer-missing-side", size=(FULL, 2.5), kind="graph",
        alt="The square of four states for HCl with its numbers. In the gas +1372.8 kJ/mol, in water -41.7 kJ/mol, and the two upright ways together -1414.5 kJ/mol.")
def cycle(c):
    gas, low = HALIDES["Cl"]["gas_gibbs"], round(5.71 * HALIDES["Cl"]["water_pKa"], 1)
    hydrogen_chloride(c, f"$+{gas:.1f}$ kJ/mol", f"${low:.1f}$ kJ/mol", f"${low:.1f} - {gas:.1f} = {low - gas:.1f}$ kJ/mol")
