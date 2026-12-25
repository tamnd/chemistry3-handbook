"""B1, The kit, fig:b1-kit-matrix. Which home lab uses which thing."""

from _b1_00 import materials
from chb.figlib import FULL, figure, tint

STUFF = materials()
PLAIN = {"water", "warm-water"}
GROUPS = [("from the kitchen and the drawer", [
              ("milk", ("milk",), "350 mL"), (r"vinegar, 5~\%", ("vinegar",), "120 mL"), ("red cabbage", ("red-cabbage",), "150 g"), ("salt", ("salt",), "18 g"), ("egg", ("egg",), "1"),
              ("apple", (7,), "300 g"), ("banana", (10,), "400 g"), ("strawberries", (12,), "100 g"), ("oil", ("vegetable-oil",), "15 mL"), ("yeast and sugar", ("yeast", "sugar"), "14 g, 20 g"),
              ("coffee filters", ("coffee-filter",), "4"), ("ice; plain hand soap", ("ice", "soap"), "200 g; 1 g"), ("paper", ("paper",), "a few sheets")]),
          ("from the pharmacy and other shops", [
              ("safety glasses", ("safety-glasses",), "a pair each"), ("thermometer", ("thermometer",), "1"), ("pocket scale, 0.01 g", ("pocket-scale",), "1"),
              ("syringe, no needle", ("syringe",), "1"), ("iodine; vitamin C; gloves", ("iodine-tincture", "vitamin-c", "gloves"), "a drop; 1; a pair"),
              (r"rubbing alcohol, 70~\%", ("rubbing-alcohol",), "50 mL")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names if isinstance(name, str)}
assert SHOWN | PLAIN | {"fruit"} == set(STUFF), (SHOWN | PLAIN | {"fruit"}) ^ set(STUFF)
assert STUFF["fruit"] == {7, 10, 12} and STUFF["safety-glasses"] == {2, 3, 5, 7, 10, 11, 12, 14} and STUFF["pocket-scale"] == {3} and STUFF["thermometer"] == {3, 7, 11, 14}
DX, DY = 0.46, 0.387


@figure("b1-00-kit-matrix", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A table of dots with nineteen rows of things against the fourteen chapters. Safety glasses serve in Chapters 2, 3, 5, 7, 10, 11, 12 and 14, the thermometer in 3, 7, 11 and 14, the pocket scale in 3, the syringe in 2. "
            "Milk serves in 2 and 3, vinegar in 2, 3, 5 and 7, red cabbage in 2 and 11, salt in 5, 7, 11 and 12, an egg in 5, an apple and oil in 7, a banana, iodine, vitamin C and gloves in 10, strawberries, ice, soap and alcohol in 12, "
            "yeast and sugar in 14. Chapters 1, 4, 6, 8, 9 and 13 have no dot.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((7.5 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((14.8 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.4, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] if isinstance(n, str) else {n} for n in names))
            if i % 2 == 0:
                c.polygon([(-5.5, y - DY / 2), (9.9, y - DY / 2), (9.9, y + DY / 2), (-5.5, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((14.8 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
            for ch in range(1, 15):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.6, 10.0, -(k + 0.3) * DY, 0.75)
