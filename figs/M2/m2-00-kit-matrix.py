"""M2, The kit, fig:m2-kit-matrix. Which lab uses which thing."""

from _m2_00 import FULL, STRUT, figure, materials, tint

STUFF, LABS = materials()
LABS = tuple(sorted(LABS))
NAMES = {1: ("two kinds", "of grains"), 3: ("air in", "a cup"), 4: ("a ball in", "the hole"), 8: ("a pencil", "line"), 9: ("a tray", "with gaps"), 13: ("squares", "that lean")}
GROUPS = [("from the kitchen", [("table salt", ("salt",)), ("sugar", ("sugar",)), ("water from the tap", ("water",)), ("a clean cloth", ("cloth",)), ("aluminium foil", ("aluminium-foil",)),
                                ("a small flat tray", ("tray",))]),
          ("from a shop for paper or toys", [("sheets of paper", ("paper",)), ("a soft pencil", ("pencil-lead",)), ("scissors and sticky tape", ("scissors", "sticky-tape")),
                                             ("modelling clay, 200 g", ("clay",)), ("round beads, 250", ("beads",)), ("a clear plastic cup", ("plastic-cup",))]),
          ("to borrow", [("pocket scale, 0.1 g", ("pocket-scale",)), ("hand lens of plastic", ("hand-lens",)), ("multimeter", ("multimeter",)), ("safety glasses", ("safety-glasses",))])]
SHOWN = {name for _, rows in GROUPS for _, names in rows for name in names}
assert set(STUFF) == SHOWN, set(STUFF) ^ SHOWN
assert LABS == (1, 3, 4, 8, 9, 13) == tuple(NAMES), LABS
SAY = "; ".join(f"{name} in {', '.join(map(str, sorted(set().union(*(STUFF[n] for n in names)))))}" for _, rows in GROUPS for name, names in rows)
DX, DY = 1.55, 0.4


@figure("m2-00-kit-matrix", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A table of dots with sixteen rows of things against the six chapters that have a lab with things: 1, 3, 4, 8, 9 and 13. A dot means that the lab of the chapter uses the thing: " + SAY + ".")
def views(c):
    end = len(LABS) * DX
    for k, ch in enumerate(LABS):
        c.text(((k + 0.5) * DX, 0.95), STRUT + f"Chapter {ch}", size="small", color="accent")
        for j, t in enumerate(NAMES[ch]):
            c.text(((k + 0.5) * DX, 0.53 - 0.37 * j), STRUT + t, size="small", color="muted")
    k = 0
    for head, rows in GROUPS:
        c.text((-4.5, -(k + 0.8) * DY), STRUT + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-4.6, y - DY / 2), (end, y - DY / 2), (end, y + DY / 2), (-4.6, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((-0.05, y), STRUT + name, pos="left", size="small", gap=0)
            for j, ch in enumerate(LABS):
                c.point(((j + 0.5) * DX, y), color="accent" if ch in used else "light", r=2.2 if ch in used else 0.8)
            k += 1
    c.view(-4.7, end + 0.1, -(k + 0.3) * DY, 1.2)
