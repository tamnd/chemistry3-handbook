"""T4, Chapter 12, Section 1. Five molecules with one carbon atom, and the heat that is left in each."""

from _t4_12 import ENERGY, FULL, RUNGS, arrow, burn, figure, ladder, page, rect, says, tint, words

H = 3.35


@figure("t4-12-ladder-of-one-carbon", size=(FULL, H), kind="energy-profile",
        alt="A ladder with five rungs. From the bottom to the top: methane with the oxidation number minus 4, methanol minus 2, formaldehyde 0, carbon monoxide plus 2, carbon dioxide plus 4. Beside each rung a bar shows the heat that one mole still gives when it burns: 802, 676, 527, 283 and 0 kilojoules. An arrow up says: gives electrons. An arrow down says: takes electrons.")
def way(c):
    page(c, FULL, H)
    ys = ladder(c, 3.65, 8.3, 1.05, 1.32)
    arrow(c, [(0.75, 2.2), (0.75, 5.6)], colour="ink", width=1.6)
    words(c, 0.95, 5.2, ["gives", "electrons"], pos="right")
    arrow(c, [(1.05, 4.0), (1.05, 1.0)], colour="ink", width=1.6)
    words(c, 1.2, 1.5, ["takes", "electrons"], pos="right")
    for (gas, _, _), y in zip(RUNGS, ys):
        q = burn(gas)
        if q > 1:
            rect(c, 8.9, y - 0.2, 8.9 + 0.0043 * q, y + 0.3, colour=ENERGY, fill=tint(ENERGY, 0.6))
        words(c, 9.0 + 0.0043 * max(q, 0), y + 0.05, f"{q:.0f}", pos="right", colour=ENERGY)
    c.segment((8.9, 0.6), (8.9, 6.95), width=0.9)
    words(c, 8.8, 7.5, "heat still in it, kJ for one mole", pos="right", colour="mutedtext")
    words(c, 3.65, 7.5, "oxidation number", colour="mutedtext")
    says(c, 13.3, 0.25, "computed from table values")
