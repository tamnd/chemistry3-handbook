"""P7, The kit, fig:p7-kit-matrix. Which home lab uses which thing."""

from _p7_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
PLAIN = {"water", "meter"}                           # "meter" stands for the electric kit, and the row counts the word "multimeter" of the labs
GROUPS = [("from the kitchen and the desk", [
              ("table salt", ("salt",), "1.5 g; 1.5 g; 14 g"), ("vinegar, 5 percent", ("vinegar",), "220 mL; 200 mL"), ("coffee filter", ("coffee-filter",), "2"),
              ("measuring jug", ("measuring-jug",), "1"), ("paper clips", ("paper-clips",), "10")]),
          ("from the shop for tools", [
              ("meter for volts, with clips", ("multimeter",), "1"), ("copper strip", ("copper-strip",), "3; 4; 1; 1"), ("zinc strip", ("zinc-strip",), "1; 4; 1; 1"),
              ("resistor", ("resistor",), "1; 1; 5; 5"), ("alkaline battery, 1.5 V", ("battery-1-5-v",), "2")]),
          ("from the pharmacy and other shops", [
              ("safety glasses", ("safety-glasses",), "a pair each"), ("gloves", ("gloves",), "a pair each"), ("washing soda, pure", ("washing-soda",), "5 g"),
              ("pH paper", ("ph-paper",), "4 strips")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert SHOWN | PLAIN == set(STUFF), (SHOWN | PLAIN) ^ set(STUFF)
LABS = {1, 2, 7, 12, 13}
assert STUFF["safety-glasses"] == LABS == STUFF["multimeter"] == STUFF["meter"] and STUFF["gloves"] == LABS - {13} == STUFF["copper-strip"] == STUFF["zinc-strip"] == STUFF["measuring-jug"]
assert STUFF["salt"] == {1, 2, 12} and STUFF["vinegar"] == {1, 7} and STUFF["resistor"] == {1, 2, 7, 13} and STUFF["battery-1-5-v"] == {13}
assert STUFF["coffee-filter"] == {2} and STUFF["paper-clips"] == STUFF["washing-soda"] == STUFF["ph-paper"] == {12} and set().union(*STUFF.values()) == LABS
DX, DY = 0.44, 0.42


@figure("p7-00-kit-matrix", size=(FULL, 3.4), aspect="auto", kind="map",
        alt="A table of dots with fourteen rows of things against the fourteen chapters. The meter and the safety glasses serve in Chapters 1, 2, 7, 12 and 13; gloves, a measuring jug, copper strips and zinc strips in 1, 2, 7 and 12; "
            "resistors in 1, 2, 7 and 13; table salt in 1, 2 and 12; vinegar in 1 and 7; a coffee filter in 2; paper clips, washing soda and pH paper in 12; alkaline batteries in 13. The other chapters need nothing from this list.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((7.5 * DX, 0.52), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.2, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-5.3, y - DY / 2), (9.7, y - DY / 2), (9.7, y + DY / 2), (-5.3, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((15 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
            for ch in range(1, 15):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.4, 9.8, -(k + 0.3) * DY, 0.78)
