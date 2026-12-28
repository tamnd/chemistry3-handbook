"""T4, Chapter 3, Section 6. Four sources of hydrogen: the H atoms for one C atom, and the carbon dioxide of the equation."""

from _t4_03 import FULL, GONE, H2, WATER, figure, molar, page, rect, says, tint, words

H = 2.75
ROWS = (("natural gas", "CH₄", 4), ("oil residue", "CH₁.₅", 1.5), ("coal", "C", 0), ("water, with electricity", "H₂O", None))


@figure("t4-03-four-sources", size=(FULL, H), kind="drawing",
        alt="A table of four sources of hydrogen. Natural gas has four hydrogen atoms for one carbon atom and gives 5.5 tonnes of carbon dioxide for one tonne of hydrogen by the equation. Oil residue with 1.5 gives 7.9 tonnes. Coal, taken as pure carbon, gives 10.9 tonnes. Water has no carbon, and the carbon dioxide depends on how the electricity was made.")
def way(c):
    page(c, FULL, H)
    for x, t in ((0.2, "source"), (4.3, "taken as"), (6.0, "from water"), (8.0, "CO₂ by the equation, t for 1 t H₂")):
        words(c, x, 6.35, t, pos="right", colour="mutedtext")
    c.segment((0.2, 6.0), (13.2, 6.0), width=0.8)
    for k, (name, formula, h) in enumerate(ROWS):
        y = 5.35 - 1.15 * k
        words(c, 0.2, y, name, pos="right")
        words(c, 4.3, y, formula if k != 1 else "$\\mathrm{CH_{1.5}}$", pos="right")
        if h is None:
            words(c, 6.0, y, "all H", pos="right", colour=WATER)
            words(c, 8.0, y, "0, and that of the electricity", pos="right", colour=GONE)
            continue
        made = 2 + h / 2                                    # C H_h + 2 H2O gives CO2 and this many H2
        co2 = molar("CO2") / (made * H2)
        assert round(co2, 1) == {4: 5.5, 1.5: 7.9, 0: 10.9}[h]
        words(c, 6.0, y, f"{100 * 2 / made:.0f} percent", pos="right", colour=WATER)
        rect(c, 8.0, y - 0.28, 8.0 + 0.36 * co2, y + 0.28, colour=GONE, fill=tint(GONE, 0.5))
        words(c, 8.15 + 0.36 * co2, y, f"{co2:.1f}", pos="right", colour=GONE)
    says(c, 13.2, 0.3, "computed without the fire that each of the three needs too")
