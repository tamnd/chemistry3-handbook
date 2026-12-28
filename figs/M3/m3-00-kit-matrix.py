"""M3, The kit, fig:m3-kit-matrix. Which lab uses which thing."""

from _m3_00 import FULL, STRUT, figure, materials, tint

STUFF, LABS = materials()
LABS = tuple(sorted(LABS))
NAMES = {4: ("a strip", "with a cut"), 5: ("a folded", "bridge"), 7: ("paper on", "a screen"), 9: ("spots on", "paper"), 11: ("salt that", "joins"), 12: ("a pile", "of strips"), 13: ("clay that", "sags")}
GROUPS = [("from the kitchen", [("table salt, 40 g", ("salt",)), ("wheat flour, 10 g", ("flour",)), ("cooking oil, 10 drops", ("vegetable-oil",)), ("cold water", ("water",)), ("a thin dry cloth", ("cloth",)),
                                ("two flat plastic dishes", ("plastic-dish",))]),
          ("from a desk or a shop for paper", [("sheets of paper", ("paper",)), ("scissors, blunt ends", ("scissors",)), ("modelling clay, 50 g", ("clay",)), ("a blunt wooden stick", ("blunt-stick",))]),
          ("to borrow", [("twenty equal coins", ("coin",)), ("a hand lens", ("hand-lens",)), ("safety glasses, two", ("safety-glasses",))])]
SHOWN = {name for _, rows in GROUPS for _, names in rows for name in names}
assert set(STUFF) == SHOWN, set(STUFF) ^ SHOWN
assert LABS == (4, 5, 7, 9, 11, 12, 13) == tuple(NAMES), LABS
SAY = "; ".join(f"{name} in {', '.join(map(str, sorted(set().union(*(STUFF[n] for n in names)))))}" for _, rows in GROUPS for name, names in rows)
DX, DY = 1.44, 0.4


@figure("m3-00-kit-matrix", size=(FULL, 3.1), aspect="auto", kind="map",
        alt="A table of dots with thirteen rows of things against the seven chapters that have a lab with things: 4, 5, 7, 9, 11, 12 and 13. A dot means that the lab of the chapter uses the thing: " + SAY + ".")
def views(c):
    end = len(LABS) * DX
    for k, ch in enumerate(LABS):
        c.text(((k + 0.5) * DX, 0.95), STRUT + f"Ch. {ch}", size="small", color="accent")
        for j, t in enumerate(NAMES[ch]):
            c.text(((k + 0.5) * DX, 0.53 - 0.37 * j), STRUT + t, size="small", color="muted")
    k = 0
    for head, rows in GROUPS:
        c.text((-3.25, -(k + 0.8) * DY), STRUT + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-3.35, y - DY / 2), (end, y - DY / 2), (end, y + DY / 2), (-3.35, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((-0.05, y), STRUT + name, pos="left", size="small", gap=0)
            for j, ch in enumerate(LABS):
                c.point(((j + 0.5) * DX, y), color="accent" if ch in used else "light", r=2.2 if ch in used else 0.8)
            k += 1
    c.view(-3.4, end + 0.1, -(k + 0.3) * DY, 1.2)
