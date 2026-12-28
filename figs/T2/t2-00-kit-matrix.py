"""T2, The kit, fig:t2-kit-matrix. Which home lab uses which thing."""

from _t2_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
LABS = (1, 2, 3, 4, 5, 7, 8, 11)
GROUPS = [("from the kitchen", [
              ("cold water from the tap", ("water",), "2 L"), ("warm water from the tap", ("warm-water",), "500 mL"), ("sugar", ("sugar",), "110 g"),
              ("table salt", ("salt",), "5 g"), ("cotton socks or cloths", ("cloth",), "5"), ("sheets of paper", ("paper",), "4")]),
          ("from shops", [
              ("clear cups of stiff plastic", ("plastic-cup",), "8"), ("one stiff sheet of plastic", ("plastic-sheet",), "1"),
              ("measuring jug of plastic", ("measuring-jug",), "1"), ("pocket scale", ("pocket-scale",), "1"), ("thermometer without mercury", ("thermometer",), "1"),
              ("washed sand, coarse", ("sand",), "50 g"), ("safety glasses", ("safety-glasses",), "a pair each")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert set(STUFF) == SHOWN, set(STUFF) ^ SHOWN
assert set().union(*STUFF.values()) == set(LABS)
DX, DY = 0.56, 0.41
SAY = "; ".join(f"{name} in {', '.join(str(ch) for ch in sorted(set().union(*(STUFF[n] for n in names))))}" for _, rows in GROUPS for name, names, _ in rows)


@figure("t2-00-kit-matrix", size=(FULL, 2.75), aspect="auto", kind="map",
        alt="A table of dots with thirteen rows of things against the eight chapters that have a home lab: 1, 2, 3, 4, 5, 7, 8 and 11. A dot means that the lab of the chapter uses the thing: " + SAY + ".")
def views(c):
    end = (len(LABS) + 0.6) * DX
    for k, ch in enumerate(LABS):
        c.text(((k + 0.5) * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((len(LABS) * DX / 2, 0.52), "chapter", size="small", color="muted")
    c.text((end, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.4, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-5.5, y - DY / 2), (7.0, y - DY / 2), (7.0, y + DY / 2), (-5.5, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((-0.15, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((end, y), r"\strut " + much, pos="right", size="small", gap=0)
            for j, ch in enumerate(LABS):
                c.point(((j + 0.5) * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.6, 7.1, -(k + 0.3) * DY, 0.78)
