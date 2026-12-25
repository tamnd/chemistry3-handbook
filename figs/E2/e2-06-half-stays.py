"""E2, Chapter 6: carbon given out in a year, and the part of it that stayed in the air, decade by decade."""

from _e2_06 import AIR, FINE, FULL, STUFF, Plot, figure, page, rows, tint, words

H = 3.1


@figure("e2-06-half-stays", size=(FULL, H), kind="graph",
        alt="Seven pairs of bars for the 1960s to the 2010s and for 2015 to 2024. The pale tall bars, given out, grow from 4.9 to 11.2 GtC a year. The dark bars in front of them, stayed in the air, grow from 1.7 to 5.6. Over the dark bars stand the shares: 35, 44, 48, 38, 42, 46 and 50 percent.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.0, 13.0, 7.0), (0, 7), (0, 12))
    p.axes((), range(0, 13, 2), ylabel="GtC in a year")
    data = {}
    for r in rows("E2/carbon-budget/extract/by-decade.csv"):
        data[r["period"], r["row"]] = float(r["GtC_per_year"])
    for k, name in enumerate(("1960s", "1970s", "1980s", "1990s", "2000s", "2010s", "2015-2024")):
        out, stay = data[name, "fossil"] + data[name, "land_use"], data[name, "air"]
        c.polygon([p.at(k + 0.12, 0), p.at(k + 0.88, 0), p.at(k + 0.88, out), p.at(k + 0.12, out)], fill=tint(STUFF, 0.8), color=STUFF, width=1.0)
        c.polygon([p.at(k + 0.27, 0), p.at(k + 0.73, 0), p.at(k + 0.73, stay), p.at(k + 0.27, stay)], fill=AIR, color=AIR, width=1.0)
        p.text(k + 0.5, out + 0.4, f"{out:.1f}", STUFF, size=FINE)
        p.text(k + 0.5, stay + 0.4, rf"{100 * stay / out:.0f} \%", AIR, size=FINE)
        p.text(k + 0.5, -0.55, name.replace("-", "\u2013"), size=FINE)
    c.polygon([(1.7, 6.35), (2.0, 6.35), (2.0, 6.6), (1.7, 6.6)], fill=tint(STUFF, 0.8), color=STUFF, width=0.8)
    words(c, 2.15, 6.47, "given out", STUFF, pos="right", size=FINE)
    c.polygon([(1.7, 5.8), (2.0, 5.8), (2.0, 6.05), (1.7, 6.05)], fill=AIR, color=AIR, width=0.8)
    words(c, 2.15, 5.92, "stayed in the air", AIR, pos="right", size=FINE)
