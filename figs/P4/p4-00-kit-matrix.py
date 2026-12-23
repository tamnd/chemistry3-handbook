"""P4, The kit, fig:p4-kit-matrix. Which home lab uses which thing."""

from _p4_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
PLAIN = {"water", "warm-water"}
GROUPS = [("from the kitchen", [
              ("measuring jug, plastic", ("measuring-jug",), "1; 2"), ("ice", ("ice",), "200 g"), ("dry yeast", ("yeast",), "1.5 g"), ("starch", ("starch",), "under 10 g")]),
          ("from the pharmacy and other shops", [
              ("safety glasses", ("safety-glasses",), "a pair each"), ("gloves", ("gloves",), "a pair each"), ("pocket scale, 0.01 g", ("pocket-scale",), "1"),
              ("thermometer, no mercury", ("thermometer",), "1"), ("syringe, no needle", ("syringe",), "4"), ("fizzy vitamin C tablet", ("effervescent-tablet",), "3; 5"),
              ("vitamin C tablet, not fizzy", ("vitamin-c",), "1"), ("hydrogen peroxide, 3 percent", ("hydrogen-peroxide",), "75 mL; 15 mL"), ("iodine tincture, 2 percent", ("iodine-tincture",), "3 mL")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert SHOWN | PLAIN == set(STUFF), (SHOWN | PLAIN) ^ set(STUFF)
assert STUFF["safety-glasses"] == {1, 5, 11, 15} and STUFF["gloves"] == {11, 15} == STUFF["hydrogen-peroxide"] and STUFF["pocket-scale"] == {1, 11}
assert STUFF["measuring-jug"] == {5, 6} and STUFF["thermometer"] == {5, 15} and STUFF["effervescent-tablet"] == {1, 5}
assert STUFF["ice"] == {5} and STUFF["yeast"] == {11} and STUFF["starch"] == STUFF["syringe"] == STUFF["iodine-tincture"] == STUFF["vitamin-c"] == {15}
assert set().union(*STUFF.values()) == {1, 2, 5, 6, 11, 15}
DX, DY = 0.44, 0.42


@figure("p4-00-kit-matrix", size=(FULL, 3.1), aspect="auto", kind="map",
        alt="A table of dots with thirteen rows of things against the fifteen chapters. Safety glasses serve in Chapters 1, 5, 11 and 15, gloves and hydrogen peroxide in 11 and 15, the pocket scale in 1 and 11, the thermometer in 5 and 15, "
            "fizzy tablets in 1 and 5, a measuring jug in 5 and 6, ice in 5, yeast in 11, and starch, syringes, a plain vitamin C tablet and iodine tincture in 15. The other chapters need nothing from this list.")
def matrix(c):
    for ch in range(1, 16):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((8 * DX, 0.52), "chapter", size="small", color="muted")
    c.text((16 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.6, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-5.7, y - DY / 2), (9.7, y - DY / 2), (9.7, y + DY / 2), (-5.7, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((16 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
            for ch in range(1, 16):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.8, 9.8, -(k + 0.3) * DY, 0.78)
