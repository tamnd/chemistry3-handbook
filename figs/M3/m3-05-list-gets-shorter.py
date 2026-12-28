"""M3, Chapter 5, fig:idx-shorter. Nine poles and three limits: the sleeve, the mass and the price. Diameters and masses computed from map-of-solids, prices invented."""

from _propmap import (
    FULL,
    MARK,
    SOLID,
    WRONG,
    arrow,
    figure,
    note,
    page,
    rod,
    say,
    strong_rod,
    tint,
)

KEYS = ("Al", "Mg", "CF", "Ti", "St", "Cu", "Oa", "Pi", "Ba")


@figure("m3-05-list-gets-shorter", size=(FULL, 3.3), kind="drawing",
        alt="Four rows of letters. All nine: Al, Mg, CF, Ti, St, Cu, Oa, Pi, Ba. After the limit of 12 millimetres for the sleeve, Cu, Oa, Pi and Ba are out. After the limit of 150 grams, St is out. After the limit of 2.50 coins, Ti is out. Al, Mg and CF remain.")
def shorter(c):
    page(c, FULL, 3.3)
    wide = {k: max(rod(k)[0], strong_rod(k)[0]) for k in KEYS}
    mass = {k: max(rod(k)[1], strong_rod(k)[1]) for k in KEYS}
    rows = [list(KEYS)]
    rows.append([k for k in rows[0] if wide[k] <= 12])
    rows.append([k for k in rows[1] if mass[k] <= 150])
    rows.append([k for k in rows[2] if k != "Ti"])
    assert [len(x) for x in rows] == [9, 5, 4, 3]
    words = ("stiff and strong enough", "at most 12 mm thick", "at most 150 g", "at most 2.50 coins")
    for j, row in enumerate(rows):
        y = 7.5 - 1.95 * j
        say(c, 0.3, y, words[j], pos="right")
        for i, k in enumerate(rows[max(j - 1, 0)]):
            x = 5.6 + 0.88 * i
            ink = SOLID[k]["ink"]
            there = k in row
            c.rounded_rect(x - 0.37, y - 0.33, x + 0.37, y + 0.33, 0.1, color=ink if there else "muted", width=1.0 if there else 0.6, fill=tint(ink, 0.8) if there else "white", layer=MARK)
            c.text((x, y), r"\strut " + k, color="ink" if there else "mutedtext")
            if not there:
                c.segment((x - 0.37, y - 0.33), (x + 0.37, y + 0.33), color=WRONG, width=1.4, layer=MARK)
        if j < 3:
            arrow(c, (5.6, y - 0.6), (5.6, y - 1.35), "mutedtext", 1.2)
    note(c, 13.3, 0.45, "prices invented")
