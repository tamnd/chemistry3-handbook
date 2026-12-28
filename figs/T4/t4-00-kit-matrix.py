"""T4, The kit, fig:t4-kit-matrix. Which home lab uses which thing."""

from _t4_00 import FULL, STRUT, figure, materials, tint

STUFF, LABS = materials()
LABS = tuple(sorted(LABS))
NAMES = {2: ("ten things", "and one tree"), 11: ("blue paper", "and cotton"), 13: ("one cup, two", "customers")}
OWN = {"ten things with a label, all closed": {2}, "a pencil and paper to write on": {2, 11, 13}}      # these stand in the text of the labs and not in `materials`
GROUPS = [("from the room", [("ten things with a label, all closed", (), ""), ("a pencil and paper to write on", (), "")]),
          ("from the kitchen", [("cold water from the tap", ("water",), ""), ("warm water, 50 °C at most", ("warm-water",), "400 mL"), ("a paper towel", ("paper",), "2 pieces"),
                                ("old white cotton", ("cloth",), "1 piece"), ("measuring jug", ("measuring-jug",), "1")]),
          ("from shops", [("food colour", ("food-colour",), "5 drops"), ("thin plastic cup", ("plastic-cup",), "1"), ("kitchen thermometer", ("thermometer",), "1"),
                          ("safety glasses", ("safety-glasses",), "a pair each")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert set(STUFF) == SHOWN, set(STUFF) ^ SHOWN
assert LABS == (2, 11, 13)
ROWS = [(name, OWN.get(name) or set().union(*(STUFF[n] for n in names)), much) for _, rows in GROUPS for name, names, much in rows]
SAY = "; ".join(f"{name} in {', '.join(map(str, sorted(used)))}" for name, used, _ in ROWS)
DX, DY = 2.1, 0.41


@figure("t4-00-kit-matrix", size=(FULL, 2.75), aspect="auto", kind="map",
        alt="A table of dots with eleven rows of things against the three chapters that have a home lab: 2, 11 and 13. A dot means that the lab of the chapter uses the thing: " + SAY + ".")
def views(c):
    end = len(LABS) * DX + 0.1
    for k, ch in enumerate(LABS):
        c.text(((k + 0.5) * DX, 0.9), STRUT + f"Chapter {ch}", size="small", color="accent")
        for j, t in enumerate(NAMES[ch]):
            c.text(((k + 0.5) * DX, 0.5 - 0.37 * j), STRUT + t, size="small", color="muted")
    c.text((end, 0.13), STRUT + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.5, -(k + 0.7) * DY), STRUT + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, OWN.get(name) or set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-5.6, y - DY / 2), (8.3, y - DY / 2), (8.3, y + DY / 2), (-5.6, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((-0.05, y), STRUT + name, pos="left", size="small", gap=0)
            if much:
                c.text((end, y), STRUT + much, pos="right", size="small", gap=0)
            for j, ch in enumerate(LABS):
                c.point(((j + 0.5) * DX, y), color="accent" if ch in used else "light", r=2.2 if ch in used else 0.8)
            k += 1
    c.view(-5.7, 8.4, -(k + 0.3) * DY, 1.15)
