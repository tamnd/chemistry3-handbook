"""P3, Chapter 13, fig:sqz-road-to-ideal. From tables of the pure gases to a share of ammonia."""

from _p3_13 import ATM, HF, HOT, LEAF, ROSE, SKY, ammonia_heat, gibbs, page, share, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
assert round(ammonia_heat(HOT), 1) == -105.7 and round(gibbs(HOT), 1) == 59.7 and round(100 * share(HOT, 100 * ATM), 1) == 16.2 and HF == -45.898


@figure("p3-13-road-to-ideal", size=(FULL, 3.2), kind="drawing",
        alt="Five boxes one after the other. The heat of formation from a calorimeter, minus 45.90 kilojoules per mole. The "
            "heat capacities of the warm gases give minus 105.7 at 450 degrees. The entropies give the standard Gibbs energy "
            "plus 59.7. That gives K, 4.90 times ten to the minus five. Only in the last step the pressure of 100 atmospheres "
            "comes in and gives 16.2 percent. The tube had 16.35.")
def road_to_ideal(c):
    page(c, FULL, 3.2)
    rows = (
        ("1", "heat of formation at 25 °C", "from a calorimeter", "$-45.90$ kJ/mol"),
        ("2", "heat capacities of three gases", "by warming", "$\\Delta H^\\circ = -105.7$ kJ/mol"),
        ("3", "entropies of three gases", "from heat and light", "$\\Delta G^\\circ = +59.7$ kJ/mol"),
        ("4", "one exponential", "at 450 °C", "$K = 4.90\\times10^{-5}$"),
        ("5", "one square root", "at 100 atm", "16.2 percent"),
    )
    for k, (n, a, b, v) in enumerate(rows):
        y = 7.35 - 1.4 * k
        colour = LEAF if k == 4 else SKY
        c.circle((0.8, y), 0.34, fill=colour, color=colour, width=0.8)
        words(c, (0.8, y), n, color="white")
        c.rounded_rect(1.5, y - 0.48, 8.6, y + 0.48, 0.12, fill=tint(colour, 0.9), color=colour, width=0.8)
        words(c, (1.65, y), a, pos="right", gap=0)
        words(c, (8.45, y), b, pos="left", color="mutedtext", gap=0)
        (c.text if v.startswith("$") else lambda p, t, **o: words(c, p, t, **o))((8.75, y), v, pos="right", gap=2)
        if k < 4:
            c.arrow((0.8, y - 0.38), (0.8, y - 1.02), color="muted", width=1.1)
    words(c, (8.75, 1.15), "the tube of 1923: 16.35", pos="right", color=ROSE, gap=2)
