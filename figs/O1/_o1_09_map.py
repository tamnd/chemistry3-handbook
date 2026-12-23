"""The map of the shares of alkene of O1, Chapter 9: five bromides, three kinds of partner. Shared by fig:eli-map and fig:eli-check-map."""

from _o1_09 import table

BROMIDES = ("bromomethane", "bromoethane", "1-bromo-2-methylpropane", "2-bromopropane", "2-bromo-2-methylpropane")
PARTNERS = (("good nucleophile,", "weak base"), ("the solvent only", "(a weak base)"), ("strong base:", "ethoxide"))
_strong = {(r["base_mol_per_L"], r["bromide"]): r["alkene_percent"] for r in table("elimination-1948", "strong-base-55")}
_alone = {(r["substance"], r["ethanol_percent"], r["celsius"]): float(r["alkene_percent"]) for r in table("elimination-1948", "no-base") if r["alkene_percent"]}
_tert = {r["ethoxide_mol_per_L"]: float(r["alkene_percent"]) for r in table("elimination-1948", "tertiary") if r["bromide"] == "2-bromo-2-methylpropane" and r["alkene_percent"]}
NONE = ("0", "no H next door", "structure")
OPEN = ("open", "", "open")
# (what stands in the field, the conditions, how it is known)
MAP = {
    "bromomethane": (NONE, NONE, NONE),
    "bromoethane": (OPEN, OPEN, (f"{float(_strong['1 or more', 'bromoethane']):.0f}", "55 °C", "measured")),
    "1-bromo-2-methylpropane": (OPEN, OPEN, (_strong["0.1", "1-bromo-2-methylpropane"], "55 °C", "measured")),
    "2-bromopropane": (OPEN, (f"{_alone['2-bromopropane', '60', '80']:.0f}", "80 °C", "measured"), (_strong["1 or more", "2-bromopropane"], "55 °C", "measured")),
    "2-bromo-2-methylpropane": (OPEN, (f"{_tert['0']:.0f}", "25 °C", "measured"), (f"{max(_tert.values()):.0f}", "25 °C", "measured")),
}
assert [MAP[b][2][0] for b in BROMIDES] == ["0", "1", "60", "79", "91"] and MAP["2-bromopropane"][1][0] == "5" and MAP["2-bromo-2-methylpropane"][1][0] == "19"
