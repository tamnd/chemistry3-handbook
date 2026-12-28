"""Q1, The kit, fig:q1-kit-matrix. Which lab uses which thing."""

from _q1_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
GROUPS = [("from the house", [
              ("table salt, dry", ("salt",), "200 g"), ("sheets of paper", ("paper",), "3"), ("dice, or a phone that rolls them", ("dice",), "2")]),
          ("from shops", [
              ("LED: a red, a green, a blue", ("led",), "3"), ("resistor, 100 ohm", ("resistor",), "5"), ("battery, 1.5 V", ("battery-1-5-v",), "2"), ("multimeter, for volts", ("multimeter",), "1"),
              ("wide rubber bands, new", ("rubber-band",), "8"), ("safety glasses", ("safety-glasses",), "a pair each"), ("pocket scale", ("pocket-scale",), "1")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert set(STUFF) == SHOWN, set(STUFF) ^ SHOWN
assert STUFF["led"] == STUFF["resistor"] == STUFF["battery-1-5-v"] == STUFF["multimeter"] == {2} and STUFF["dice"] == {3} and STUFF["paper"] == {6}
assert STUFF["salt"] == STUFF["rubber-band"] == STUFF["safety-glasses"] == STUFF["pocket-scale"] == {4}
DX, DY = 0.44, 0.42


@figure("q1-00-kit-matrix", size=(FULL, 2.53), aspect="auto", kind="map",
        alt="A table of dots with ten rows of things against the fourteen chapters. Three LEDs, five resistors of 100 ohm, two batteries of 1.5 volts and a multimeter serve in Chapter 2, two dice in Chapter 3; dry table salt, new wide rubber bands, "
            "safety glasses and a pocket scale in Chapter 4; and paper in Chapter 6. The other chapters need nothing from this list.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((7.5 * DX, 0.52), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.6, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-5.7, y - DY / 2), (9.2, y - DY / 2), (9.2, y + DY / 2), (-5.7, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((15 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
            for ch in range(1, 15):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.8, 9.3, -(k + 0.3) * DY, 0.78)
