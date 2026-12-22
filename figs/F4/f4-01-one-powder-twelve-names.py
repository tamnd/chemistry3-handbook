"""F4, Chapter 1, fig:nam-opening. A spoon of white powder and twelve of its names. All twelve stand in the list of names of
one record of PubChem (sodium bicarbonate, 516892), read on 23 December 2026."""

from _f4_names import COUNT, card, heap, page, tint

from chb.figlib import FULL, figure

LEFT = (("baking soda", "a packet"), ("bicarbonate of soda", "another packet"), ("sodium bicarbonate", "the pharmacy"),
        ("natrium bicarbonicum", "pharmacy Latin"))
RIGHT = (("sodium hydrogencarbonate", "the laboratory"), ("sodium acid carbonate", "an old book"),
         ("monosodium carbonate", "a trader"), ("Natriumhydrogenkarbonat", "German"))
TOP = (("E 500(ii)", "a list of ingredients"), ("Sel de Vichy", "a French spa"))
LOW = (("144-55-8", "a register"), ("carbonic acid monosodium salt", "an index"))
assert len(LEFT + RIGHT + TOP + LOW) == 12


@figure("f4-01-one-powder-twelve-names", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A spoon with a heap of white powder. Twelve cards stand round it, each with one name of the powder and the place "
            "where people use it: baking soda, bicarbonate of soda, sodium bicarbonate, natrium bicarbonicum, E 500(ii), "
            "Sel de Vichy, 144-55-8, carbonic acid monosodium salt, sodium hydrogencarbonate, sodium acid carbonate, "
            "monosodium carbonate and Natriumhydrogenkarbonat.")
def one_powder_twelve_names(c):
    page(c, FULL, 3.0)
    for (names, x) in ((LEFT, 1.85), (RIGHT, 11.35)):
        for k, (name, note) in enumerate(names):
            card(c, x, 6.6 - 1.65 * k, name, 3.6 if x < 5 else 4.1, note)
    for (name, note), x, w in zip(TOP, (5.15, 7.8), (1.9, 2.4)):
        card(c, x, 7.0, name, w, note)
    card(c, 6.45, 2.45, LOW[0][0], 1.9, LOW[0][1])
    card(c, 6.45, 0.95, LOW[1][0], 4.75, LOW[1][1])
    # the spoon
    c.path([(5.3, 4.35), (5.75, 3.85), (7.0, 3.85), (7.5, 4.35), (8.85, 4.75)], width=2.2, color="muted")
    c.polygon([(5.3, 4.35), (5.75, 3.85), (7.0, 3.85), (7.5, 4.35)], fill=tint(COUNT, 0.93), color="ink", width=1.0)
    heap(c, 6.4, 4.35, 2.1, 1.0)
