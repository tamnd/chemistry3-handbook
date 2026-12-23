"""P3, The kit, fig:p3-kit-matrix. Which home or paper lab uses which thing."""

from _p3_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
PLAIN = {"water", "warm-water"}
GROUPS = [("from the kitchen", [
              ("ice cubes", ("ice",), "200 g"), ("salt", ("salt",), "22 g"), ("sugar", ("sugar",), "50 g"), ("a carrot", ("carrot-in-water",), "50 g"),
              ("sparkling water", ("sparkling-water",), "200 mL"), ("toothpick", ("toothpicks",), "1"), ("paper and card", ("paper",), "6 sheets"),
              ("cloth", ("cloth",), "2"), ("measuring jug", ("measuring-jug",), "1")]),
          ("from a shop", [
              ("safety glasses", ("safety-glasses",), "a pair each"), ("thermometer, 0.1 °C", ("thermometer",), "1"), ("pocket scale, 0.01 g", ("pocket-scale",), "1"),
              ("syringe with a cap", ("syringe",), "1"), ("sand, washed", ("sand",), "50 g")])]
SHOWN = {name for _, rows in GROUPS for _, names, _ in rows for name in names}
assert SHOWN | PLAIN == set(STUFF), (SHOWN | PLAIN) ^ set(STUFF)
assert STUFF["safety-glasses"] == {1, 2, 3, 4, 7, 9, 10, 11} == STUFF["thermometer"]
assert STUFF["pocket-scale"] == {1, 2, 3, 4, 5, 10, 11} and STUFF["syringe"] == {9} and STUFF["sand"] == {2}
DX, DY = 0.48, 0.4


@figure("p3-00-kit-matrix", size=(FULL, 2.95), aspect="auto", kind="map",
        alt="A table of dots with fourteen rows of things against the fourteen chapters. Safety glasses and the thermometer serve in Chapters 1, 2, 3, 4, 7, 9, 10 and 11, the pocket scale in 1, 2, 3, 4, 5, 10 and 11, the syringe in 9, "
            "sand in 2, ice in 1, 3, 4, 10 and 11, salt in 7 and 11, sugar, a carrot and a measuring jug in 11, sparkling water and a toothpick in 10. Chapters 6, 8, 12, 13 and 14 need nothing from a shop.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((7.5 * DX, 0.5), "chapter", size="small", color="mutedtext")
    c.text((15 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="mutedtext", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-5.4, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, names, much) in enumerate(rows):
            y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
            if i % 2 == 0:
                c.polygon([(-5.5, y - DY / 2), (9.9, y - DY / 2), (9.9, y + DY / 2), (-5.5, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((15 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
            for ch in range(1, 15):
                c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
            k += 1
    c.view(-5.6, 10.0, -(k + 0.3) * DY, 0.75)
