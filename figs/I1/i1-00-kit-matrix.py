"""I1, The kit, fig:i1-kit-matrix. Which home lab uses which thing."""

from _i1_00 import materials, tint
from chb.figlib import FULL, figure

STUFF = materials()
PLAIN = {"water", "warm-water"}
ROWS = [("paper", ("paper",), "1 to 4 sheets"), ("dry beans", ("dry-beans",), "10 g or 20 g"), ("modelling clay", ("clay",), "100 g or 200 g"), ("toothpicks", ("toothpicks",), "20"),
        ("woollen yarn", ("wool-yarn",), "20 cm"), ("table salt", ("salt",), "40 g"), ("wide plastic dish", ("plastic-dish",), "1"), ("vinegar, 5 percent", ("vinegar",), "200 mL"), ("egg", ("egg",), "1"),
        ("red cabbage", ("red-cabbage",), "50 g"), ("sparkling water", ("sparkling-water",), "100 mL"), ("coffee filter", ("coffee-filter",), "1"), ("pocket scale, 0.01 g", ("pocket-scale",), "1"),
        ("safety glasses", ("safety-glasses",), "a pair each")]
SHOWN = {name for _, names, _ in ROWS for name in names}
assert SHOWN | PLAIN == set(STUFF), (SHOWN | PLAIN) ^ set(STUFF)
assert STUFF["safety-glasses"] == {2, 6, 10} and STUFF["pocket-scale"] == {2, 6} and STUFF["dry-beans"] == {2, 7} and STUFF["clay"] == {5, 9}
assert set().union(*STUFF.values()) == {1, 2, 3, 5, 6, 7, 8, 9, 10}
DX, DY = 0.48, 0.42


@figure("i1-00-kit-matrix", size=(FULL, 2.68), aspect="auto", kind="map",
        alt="A table of dots with fourteen rows of things against the fourteen chapters. Paper serves in Chapters 1, 2, 3, 5, 7, 8 and 10, dry beans in 2 and 7, modelling clay in 5 and 9, toothpicks in 9, woollen yarn in 3, "
            "salt and a wide plastic dish in 2, vinegar and an egg in 6, red cabbage, sparkling water and a coffee filter in 10, the pocket scale in 2 and 6, safety glasses in 2, 6 and 10. Chapters 4, 11, 12, 13 and 14 need nothing but a pencil.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((7.5 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    for k, (name, names, much) in enumerate(ROWS):
        y, used = -(k + 0.7) * DY, set().union(*(STUFF[n] for n in names))
        if k % 2 == 0:
            c.polygon([(-4.4, y - DY / 2), (10.2, y - DY / 2), (10.2, y + DY / 2), (-4.4, y + DY / 2)], fill=tint("accent", 0.93), color=None)
        c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
        c.text((15 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
        for ch in range(1, 15):
            c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
    c.view(-4.5, 10.3, -(len(ROWS) + 0.3) * DY, 0.75)
