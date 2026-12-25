"""T1, The kit, fig:t1-kit-matrix. Which home lab uses which thing."""

from _t1_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
LABS = (2, 3, 5, 6, 8, 10)
GROUPS = [("from the kitchen", [
              ("cold water from the tap", ("water",), "as the lab says"), ("warm water, 50 °C at most", ("warm-water",), "500 mL"), ("slice of bread", ("slice-of-bread",), "2"),
              ("table salt", ("salt",), "70 g"), ("ice", ("ice",), "200 g"), ("coffee filter", ("coffee-filter",), "9"), ("empty drink bottle of plastic", ("drink-bottle",), "1 for each time")]),
          ("from shops", [
              ("measuring jug of plastic", ("measuring-jug",), "2"), ("pocket scale", ("pocket-scale",), "1"), ("thermometer without mercury", ("thermometer",), "1"),
              ("washed sand, coarse", ("sand",), "50 g"), ("drawing pin", ("drawing-pin",), "1"), ("safety glasses", ("safety-glasses",), "a pair each")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert set(STUFF) == SHOWN, set(STUFF) ^ SHOWN
assert set().union(*STUFF.values()) == set(LABS)
STUFF["safety-glasses"] = STUFF["safety-glasses"] | {10}      # the adult who makes the holes in the bottle; the safety box says so
DX, DY = 0.62, 0.41


@figure("t1-00-kit-matrix", size=(FULL, 2.75), aspect="auto", kind="map",
        alt="A table of dots with thirteen rows of things against the six chapters that have a home lab: 2, 3, 5, 6, 8 and 10. Cold water serves in all of them but Chapter 3; warm water of 50 degrees at most in Chapter 8; bread in Chapter 3; table salt, coffee filters and washed sand in Chapter 5; ice in Chapter 6; an empty drink bottle in 5 and 10; a measuring jug in 2, 5, 6, 8 and 10; a pocket scale in 3, 5 and 8; a thermometer in 6 and 8; a drawing pin in 10; safety glasses in 5 and 10.")
def matrix(c):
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
