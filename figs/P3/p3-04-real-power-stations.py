"""P3, Chapter 4, fig:one-real-power-stations. Eight power stations and their limits, from the table of esposito2010."""

from _p3_04 import GREY, STOCK, WORK, page, say, tint

from chb.figlib import FULL, figure

H = 2.42
STATIONS = (("Heysham", 727, 288, 0.40), ("Sizewell B", 581, 288, 0.36), ("West Thurrock", 838, 298, 0.36), ("Doel 4", 566, 283, 0.35),
            ("Cofrentes", 562, 289, 0.34), ("Almaraz II", 600, 290, 0.34), ("CANDU", 573, 298, 0.30), ("Calder Hall", 583, 298, 0.19))
LIMIT = {n: 1 - c / h for n, h, c, _ in STATIONS}
PART = sorted(s / LIMIT[n] for n, _, _, s in STATIONS)
assert round(LIMIT["Heysham"], 2) == 0.60 and [round(p, 2) for p in (PART[0], PART[1], PART[-1])] == [0.39, 0.56, 0.71]


@figure("p3-04-real-power-stations", size=(FULL, H), kind="graph",
        alt="Eight rows with two bars each, the real share and the limit in percent: Heysham 40 of 60, Sizewell B 36 of 50, West Thurrock 36 of 64, Doel 4 35 of 50, Cofrentes "
            "34 of 49, Almaraz II 34 of 52, CANDU 30 of 48, Calder Hall 19 of 49.")
def stations(c):
    page(c, FULL, H)
    x0, unit, top, step = 5.2, 10.9 / 100, 5.32, 0.62
    say(c, 0, top + 0.62, "station", "mutedtext", "right", gap=0)
    say(c, 4.85, top + 0.62, "hot and cold side", "mutedtext", "left", gap=0)
    say(c, x0 + 40 * unit, top + 0.62, "largest share", "mutedtext", "right", gap=0)
    say(c, x0, top + 0.62, "became work", WORK, "right", gap=0)
    for k, (name, hot, cold, s) in enumerate(STATIONS):
        y = top - k * step
        lim = 100 * LIMIT[name]
        c.polygon([(x0, y - 0.2), (x0 + lim * unit, y - 0.2), (x0 + lim * unit, y + 0.2), (x0, y + 0.2)], fill=tint(GREY, 0.82), color=GREY, width=0.6)
        c.polygon([(x0, y - 0.2), (x0 + 100 * s * unit, y - 0.2), (x0 + 100 * s * unit, y + 0.2), (x0, y + 0.2)], fill=tint(WORK, 0.55), color=WORK, width=0.8)
        say(c, 0, y, name, pos="right", gap=0)
        say(c, 4.85, y, f"${hot}$ K, ${cold}$ K", "mutedtext", "left", gap=0)
        say(c, x0 + 0.1, y, f"{100 * s:.0f} \\%", pos="right", gap=0)
        say(c, x0 + lim * unit, y, f"{lim:.0f} \\%", "mutedtext", "right", gap=3)
    c.segment((x0, top + 0.35), (x0, top - 7 * step - 0.3), color=STOCK, width=1.0)
    say(c, x0, 0.32, "of the heat from the hot side", "mutedtext", "right", gap=0)
