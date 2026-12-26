"""E1, The kit, fig:e1-kit-matrix. Which home lab uses which thing."""

from _e1_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
PLAIN_WATER = {"water", "warm-water", "rain-water"}
GROUPS = [("from the kitchen and the drawer", [
              (r"vinegar for food, 5\,\%", ("vinegar",), "80 mL"), ("an egg, boiled before; toothpaste", ("egg", "toothpaste"), "1; a little"), ("tea bags", ("tea-bag",), "3"),
              ("a lemon; oranges", ("fruit",), "1; 3 or 4"), ("flour, yeast, sugar", ("flour", "yeast", "sugar"), "100 g of flour"), ("milk, baking soda", ("milk", "baking-soda"), "100 mL, 1 g"),
              ("filter, paper bag, clips, coins", ("coffee-filter", "paper-bag", "paper-clips", "coin"), "20 coins"), ("food colour", ("food-colour",), "4 mL"),
              ("measuring jug", ("measuring-jug",), "1"), ("a bar of soap", ("soap",), "2 g"), ("wool yarn", ("wool-yarn",), "5 threads")]),
          ("from the pharmacy and other shops", [
              ("safety glasses", ("safety-glasses",), "a pair each"), ("gloves", ("gloves",), "a pair each"),
              (r"iodine tincture 2\,\%, vitamin C, starch", ("iodine-tincture", "vitamin-c", "starch"), "4.5 mL, 1, 5 g"), ("washing soda", ("washing-soda",), "2 g"),
              ("calcium lactate", ("calcium-lactate",), "2.5 g"), ("pocket scale", ("pocket-scale",), "1"), ("thermometer", ("thermometer",), "1"),
              ("syringes, no needle", ("syringe",), "1 to 4"), ("diffraction film, candle", ("diffraction-film", "candle"), "1 of each")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert SHOWN | PLAIN_WATER == set(STUFF), SHOWN ^ set(STUFF)
assert STUFF["safety-glasses"] == {1, 3, 6, 7, 8, 9, 10, 12, 14} and STUFF["syringe"] == {1, 6, 8, 14} and STUFF["pocket-scale"] == {1, 7, 8} and STUFF["thermometer"] == {7, 10}
DX, DY = 0.46, 0.38


@figure("e1-00-kit-matrix", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A table of dots with twenty rows of things against the fourteen chapters. Safety glasses serve in Chapters 1, 3, 6, 7, 8, 9, 10, 12 and 14, gloves in 1, 8 and 14, "
            "syringes in 1, 6, 8 and 14, the pocket scale in 1, 7 and 8, the thermometer in 7 and 10, vinegar in 3, 9 and 10. Most other things serve in one chapter. Chapters 4 and 13 need nothing.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((7.5 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-6.2, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-6.3, y - DY / 2), (9.8, y - DY / 2), (9.8, y + DY / 2), (-6.3, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((15 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
            for ch in range(1, 15):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-6.4, 9.9, -(k + 0.3) * DY, 0.75)
