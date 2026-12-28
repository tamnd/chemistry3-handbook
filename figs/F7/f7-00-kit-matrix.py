"""F7, The kit, fig:f7-kit-matrix. Which home lab uses which thing."""

from _f7_00 import CONTENT, materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
ROWS = [("flat plastic mirror, taped", "plastic-mirror", "2 pieces"), ("modelling clay", "clay", "200 g"), ("toothpicks", "toothpicks", "30"),
        ("paper straws", "paper-straw", "3"), ("sheets of paper", "paper", "8")]
BESIDE = {"sticky-tape"}                            # the page says that tape stands only on the page of its lab
assert {name for _, name, _ in ROWS} | BESIDE == set(STUFF), set(STUFF)
PLAN = {"plastic-mirror": {1, 3}, "clay": {2, 8, 11, 12, 14}, "toothpicks": {2, 14}, "paper-straw": {8, 11, 12}, "paper": {1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14}}
THERE = {int(p.parent.name[:2]) for p in CONTENT.glob("[0-9][0-9]-*/chapter.yaml")}
for _name, _chapters in PLAN.items():
    assert set(STUFF[_name]) == _chapters & THERE, (_name, STUFF[_name])
for _, _name, _much in ROWS:                                                   # the last column is the largest amount in one lab
    assert max(float(v.split(" ")[0]) for v in STUFF[_name].values()) <= float(_much.split(" ")[0]), (_name, STUFF[_name])
DX, DY = 0.46, 0.46


@figure("f7-00-kit-matrix", size=(FULL, 1.5), aspect="auto", kind="map",
        alt="A table of dots with five rows of things against the fourteen chapters. A flat plastic mirror with tape serves in Chapters 1 and 3, modelling clay in 2, 8, 11, 12 and 14, toothpicks in 2 and 14, paper straws in 8, 11 and 12, "
            "and paper in all chapters but 9. One lab needs at most 2 mirrors, 200 grams of clay, 30 toothpicks, 3 straws and 8 sheets of paper.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((7.5 * DX, 0.52), "chapter", size="small", color="muted")
    c.text((15.1 * DX, 0.08), r"\strut " + "for one lab", pos="right", size="small", color="muted", gap=0)
    for k, (words, name, much) in enumerate(ROWS):
        y = -(k + 0.8) * DY
        if k % 2 == 0:
            c.polygon([(-4.9, y - DY / 2), (9.1, y - DY / 2), (9.1, y + DY / 2), (-4.9, y + DY / 2)], fill=tint("accent", 0.93), color=None)
        c.text((-4.75, y), r"\strut " + words, pos="right", size="small", gap=0)
        c.text((15.1 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
        for ch in range(1, 15):
            used = ch in PLAN[name]
            c.point((ch * DX, y), color="accent" if used else "light", r=2.2 if used else 0.8)
    c.view(-5.0, 9.2, -5.4 * DY, 0.78)
