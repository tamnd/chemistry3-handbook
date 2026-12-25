"""O3, Chapter 4, fig:sup-problem-missing. The cycle of hydrogen chloride with one unknown."""

from _o3_04 import HALIDES, hydrogen_chloride

from chb.figlib import FULL, figure


@figure("o3-04-problem-missing-side", size=(FULL, 2.5), kind="graph",
        alt="A square of four states for HCl. In the gas the way from HCl to its two ions costs +1372.8 kJ/mol. In water it is 5.71 kJ/mol times -7.3. The two upright ways "
            "together have a question mark.")
def cycle(c):
    x = HALIDES["Cl"]
    hydrogen_chloride(c, f"$+{x['gas_gibbs']:.1f}$ kJ/mol", f"$5.71\\ \\mathrm{{kJ/mol}} \\times ({x['water_pKa']:.1f})$", "?")
