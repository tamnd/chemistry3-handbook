"""A1, The kit, fig:a1-kit-matrix. Which home lab uses which thing."""

from _a1_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
PLAIN = {"water", "warm-water"}
GROUPS = [("from the kitchen and the drawer", [
              ("dry beans, two sorts", ("dry-beans",), "100 pieces"), ("salt", ("salt",), "10 g"), ("sugar, baking soda", ("sugar", "baking-soda"), "5 g, 5 g"), ("lemons; red cabbage", ("fruit", "red-cabbage"), "2; 50 g"),
              ("tea bags", ("tea-bag",), "3"), ("food colour, blue", ("food-colour",), "1 mL"), ("coffee filters", ("coffee-filter",), "2"), ("paper bag", ("paper-bag",), "1"), ("coin", ("coin",), "1"), ("a die", ("dice",), "1"),
              ("paper", ("paper",), "1 to 4 sheets"), ("measuring jug", ("measuring-jug",), "1"), ("wide plastic dishes", ("plastic-dish",), "2")]),
          ("from the pharmacy and other shops", [
              ("safety glasses", ("safety-glasses",), "a pair each"), ("gloves", ("gloves",), "a pair each"), ("pocket scale, 0.01 g", ("pocket-scale",), "1"),
              ("syringe, no needle", ("syringe",), "1"), ("washing soda", ("washing-soda",), "7.5 g"), ("citric acid", ("citric-acid",), "5 g"), ("play sand, washed", ("sand",), "40 g")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert SHOWN | PLAIN == set(STUFF), (SHOWN | PLAIN) ^ set(STUFF)
assert STUFF["safety-glasses"] == {2, 3, 5, 9, 10, 11} and STUFF["pocket-scale"] == {2, 3, 5, 9, 10, 14} and STUFF["syringe"] == {11} and STUFF["gloves"] == {5} and STUFF["dice"] == {11}
assert set().union(*STUFF.values()) == {1, 2, 3, 5, 9, 10, 11, 14}
DX, DY = 0.48, 0.387


@figure("a1-00-kit-matrix", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A table of dots with twenty rows of things against the fourteen chapters. Safety glasses serve in Chapters 2, 3, 5, 9, 10 and 11, the pocket scale in 2, 3, 5, 9, 10 and 14, the syringe in 11, gloves, washing soda, "
            "citric acid, a lemon and red cabbage in 5, beans and a paper bag in 1, sand in 2, coffee filters in 2 and 5, wide plastic dishes in 9, a coin in 14, a die in 11, tea in 10, food colour in 10 and 11. Chapters 4, 6, 7, 8, 12 and 13 need nothing from a shop.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((7.5 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.4, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-5.5, y - DY / 2), (9.9, y - DY / 2), (9.9, y + DY / 2), (-5.5, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((15 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
            for ch in range(1, 15):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.6, 10.0, -(k + 0.3) * DY, 0.75)
