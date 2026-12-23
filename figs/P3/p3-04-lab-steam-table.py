"""P3, Chapter 4, fig:one-lab-steam-table. An empty page for the numbers of the lab."""

from _p3_04 import BIG, COLD, ENTROPY, GREY, HEAT, STOCK, page, say, tint

from chb.figlib import FULL, figure

H = 3.5
ROWS = (("warm at 1 bar", "three steps", HEAT), ("press at 200 °C", "five strips", HEAT), ("path A", "", HEAT), ("press at 140 °C", "five strips", COLD), ("warm at 2 bar", "three steps", COLD),
        ("path B", "", COLD))


@figure("p3-04-lab-steam-table", size=(FULL, H), kind="drawing",
        alt="A page with empty places. Rows: warm at 1 bar, press at 200 degrees, path A, press at 140 degrees, warm at 2 bar, path B. Columns: work, change of the energy, heat, entropy. An arrow joins the entropies of "
            "path A and path B: the same?")
def empty(c):
    page(c, FULL, H)
    cols, w, h = (6.15, 7.85, 9.55, 11.25), 1.35, 0.6
    for x, t, col in zip(cols, ("$w$, J", r"$\Delta U$, J", "$q$, J", r"$\Delta S$, J/K"), ("ink", "ink", HEAT, ENTROPY), strict=True):
        say(c, x, 8.1, t, col)
    c.segment((0, 7.65), (12.05, 7.65), color=STOCK, width=0.9)
    ends = []
    for k, (name, how, col) in enumerate(ROWS):
        y = 7.05 - 0.95 * k - (0.45 if k > 2 else 0)
        path = not how
        say(c, 0.2, y, name, col if path else "ink", "right", gap=0, size="large" if path else "")
        if how:
            say(c, 5.2, y, how, "mutedtext", "left", gap=0, size="small")
        for i, x in enumerate(cols):
            if (path or how == "three steps") and i < 2:
                continue
            last = path and i == 3
            c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, color=ENTROPY if last else col if path else GREY, fill=tint(ENTROPY, 0.88) if last else "white",
                           width=1.4 if path else 0.7)
        if path:
            ends.append(y)
        if k == 2:
            c.segment((0, y - 0.7), (12.05, y - 0.7), color=GREY, width=0.5)
    x = cols[3] + w / 2
    c.path([(x + 0.08, ends[0]), (x + 0.45, ends[0]), (x + 0.45, ends[1]), (x + 0.08, ends[1])], color=ENTROPY, width=1.3, arrow="<->")
    say(c, x + 0.6, sum(ends) / 2 + 0.22, "the", ENTROPY, "right", gap=0)
    say(c, x + 0.6, sum(ends) / 2 - 0.22, "same?", ENTROPY, "right", gap=0)
    assert x + 1.3 < BIG
