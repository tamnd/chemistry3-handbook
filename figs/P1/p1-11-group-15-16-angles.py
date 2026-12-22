"""P1, Chapter 11, fig:sha-group-15-16-angles. The angles of the hydrides of groups 15 and 16, from row 2 to row 5."""

from _p1_11e import PERIODS

from chb.figlib import WIDE, domains, figure, molecules
from chb.figlib import physics as ph

RECORDS = {"NH_3": "structures/ammonia.yaml", "PH_3": "structures/phosphane.yaml", "AsH_3": "structures/arsane.yaml",
           "H_2O": "structures/water.yaml", "H_2S": "structures/hydrogen-sulfide.yaml", "H_2Se": "structures/hydrogen-selenide.yaml"}
for _, _a, _x, _b, _y in PERIODS[:3]:
    for _name, _value in ((_a, _x), (_b, _y)):
        assert abs(domains.angle(molecules.structure(RECORDS[_name]), 2, 1, 3) - _value) < 0.06, _name


@figure("p1-11-group-15-16-angles", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="The angle between two bonds to hydrogen against the row of the periodic table. Ammonia and water are at 106.7 "
            "and 104.5 degrees. From row 2 to row 3 both lines fall steeply, to 93.3 degrees for phosphane and 92.1 degrees for "
            "hydrogen sulfide. In rows 4 and 5 they come closer and closer to 90 degrees.")
def group_15_16_angles(c):
    f = ph.Frame(c, (1.6, 5.7), (87, 111.5))
    f.axes(r"\text{row}", r"\theta", "", r"^\circ", xticks=[2, 3, 4, 5], yticks=[90, 95, 100, 105, 110], grid=False)
    for y, words in ((109.47, "four equal groups, 109.5°"), (90, "right angle, 90°")):
        c.path([(1.6, y), (5.55, y)], color="muted", width=0.9, dash="dashed")
        c.text((5.55, y) if y > 100 else (1.65, y), words, pos="above left" if y > 100 else "below right", color="mutedtext", gap=1)
    for col, dash, hollow, place in ((1, "solid", False, "above right"), (3, "dashed", True, "below left")):
        c.path([(r[0], r[col + 1]) for r in PERIODS], color="accent", width=1.4, dash=dash)
        for r in PERIODS:
            c.point((r[0], r[col + 1]), r=2.6, hollow=hollow, color="accent")
            c.label((r[0], r[col + 1]), r"\mathrm{" + r[col] + "}", pos="below" if r[0] == 4 and hollow else place, gap=6 if r[0] == 4 and hollow else 2)
