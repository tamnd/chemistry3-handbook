"""F7, Chapter 9, fig:see-six-molecules. The rows of six molecules against the rows of x, y and z."""

from _f7 import group, page, row
from _f7_08 import AMMONIA, FLAT, METHANE, WATER, counted, formula, square, tint
from _f7_09 import INFRARED, lights

from chb.figlib import FULL, figure

STRAIGHT = {"N2": {"Ag": 1}, "CO2": {"Ag": 1, "B1u": 1, "B2u": 1, "B3u": 1}}               # exr:wig-straight-in-a-box, the molecule along z
ONE_PLACE = {"CO2": 1}                                                                 # the two bends share one place


@figure("f7-09-infrared-of-six-molecules", size=(FULL, 3.0), kind="drawing",
        alt="A table of six molecules. Nitrogen has only the row A g and no infrared band. Carbon dioxide has A g, B 1u, B 2u and B 3u, and the last three count, but two of them share one place: two bands. Water has two A1 and B2: three bands. Ammonia has two A1 and two E: four. Boron trifluoride has A1 prime, A2 double prime and two E prime, and all but the first count: three. Methane has A1, E and two T2, and only T2 counts: two.")
def six(c):
    page(c, FULL, 3.0)
    for x, words in ((2.0, "group"), (4.35, "row of x, y, z"), (8.6, "rows of the vibrations"), (12.55, "bands")):
        c.text((x, 7.2), words, size="small", color="mutedtext")
    c.segment((0.2, 6.85), (13.26, 6.85), width=1.0)
    list_ = (("N2", "D2h", None), ("CO2", "D2h", None), ("H2O", "C2v", WATER), ("NH3", "C3v", AMMONIA), ("BF3", "D3h", FLAT), ("CH4", "Td", METHANE))
    want = []
    for k, (name, g, places) in enumerate(list_):
        y = 6.3 - 1.08 * k
        vib = STRAIGHT[name] if places is None else counted(g, places)["rows"][3]
        light = lights(g)[0]
        c.label((0.75, y), formula(name), pos="center")
        c.label((2.0, y), group(g), pos="center")
        c.label((4.35, y), ",\\;".join(row(r) for r in light), pos="center", size="small")
        n, x = 0, 6.75
        for r, many in vib.items():
            on = r in light
            if on:
                n += many
                square(c, (x - 0.52, y - 0.32), (x + 0.52, y + 0.32), color=INFRARED, fill=tint(INFRARED, 0.82), width=1.0)
            c.label((x, y), (str(many) if many > 1 else "") + row(r), pos="center", color="ink" if on else "mutedtext")
            x += 1.25
        n -= ONE_PLACE.get(name, 0)
        if name == "CO2":
            c.segment((8.75, y - 0.45), (11.0, y - 0.45), color="muted", width=1.0)
            c.text((9.87, y - 0.65), "one place", size="tiny", color="mutedtext")
        c.text((12.55, y), str(n), color=INFRARED)
        want.append(n)
    assert want == [0, 2, 3, 4, 3, 2]
