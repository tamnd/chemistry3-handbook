"""P8, The kit, fig:p8-kit-matrix. Which home lab uses which thing."""

from _p8_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
LABS = (1, 2, 3, 4, 7, 8, 9, 10, 12, 13)
GROUPS = [("from the kitchen", [
              ("cold water from the tap", ("water",), "2 L"), ("warm water from the tap", ("warm-water",), "200 mL"), ("sheets of paper", ("paper",), "10"),
              ("washing-up liquid", ("washing-up-liquid",), "30 mL"), ("tray", ("tray",), "1"), ("starch", ("starch",), "2 g"), ("milk", ("milk",), "2 mL"),
              ("sugar", ("sugar",), "20 g"), ("table salt", ("salt",), "4 g"), ("powdered gelatine", ("gelatine",), "3.3 g"),
              ("leaves of red cabbage", ("red-cabbage",), "100 g"), ("coffee filters", ("coffee-filter",), "2"), ("drinking glass, cloth", ("drinking-glass", "cloth"), "1 each"),
              ("coin", ("coin",), "1"), ("paper clips", ("paper-clips",), "3"), ("scissors", ("scissors",), "1")]),
          ("from shops", [
              ("safety glasses", ("safety-glasses",), "a pair each"), ("clear cups of stiff plastic", ("plastic-cup",), "7"), ("small dish of plastic", ("plastic-dish",), "1"),
              ("syringe that never had a needle", ("syringe",), "1"), ("pocket scale", ("pocket-scale",), "1"), ("thermometer without mercury", ("thermometer",), "1"),
              ("measuring jug, hand lens", ("measuring-jug", "hand-lens"), "1 each")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert set(STUFF) == SHOWN, set(STUFF) ^ SHOWN
assert set().union(*STUFF.values()) == set(LABS) == STUFF["safety-glasses"]
DX, DY = 0.5, 0.335
SAY = "; ".join(f"{name} in {', '.join(str(ch) for ch in sorted(set().union(*(STUFF[n] for n in names))))}" for _, rows in GROUPS for name, names, _ in rows)


@figure("p8-00-kit-matrix", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A table of dots with rows of things against the ten chapters that have a home lab: 1, 2, 3, 4, 7, 8, 9, 10, 12 and 13. A dot means that the lab of the chapter uses the thing: " + SAY + ".")
def views(c):
    end = (len(LABS) + 0.5) * DX
    for k, ch in enumerate(LABS):
        c.text(((k + 0.5) * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((len(LABS) * DX / 2, 0.5), "chapter", size="small", color="muted")
    c.text((end, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for title, rows in GROUPS:
        c.text((-5.4, -(k + 0.7) * DY), r"\strut " + title, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-5.5, y - DY / 2), (7.4, y - DY / 2), (7.4, y + DY / 2), (-5.5, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((-0.15, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((end, y), r"\strut " + much, pos="right", size="small", gap=0)
            for j, ch in enumerate(LABS):
                c.point(((j + 0.5) * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.6, 7.5, -(k + 0.3) * DY, 0.75)
