"""E2, Chapter 6: the forcings of 2025 against 1750 as bars with their ranges."""

from _e2_06 import AIR, FINE, FULL, INK, STUFF, Plot, figure, page, rows, tint, words

H = 3.3


@figure("e2-06-forcings-by-gas", size=(FULL, H), kind="graph",
        alt="Bars against the forcing from minus 1.5 to 4 watts for each square metre. To the right: carbon dioxide 2.37, methane 0.57, nitrous oxide 0.23, CFCs and others 0.41, ozone 0.48. To the left: haze by its light minus 0.20, haze by the clouds minus 0.76 with a long thin line. The lowest bar, all together, is 3.10 with a long thin line.")
def draw(c):
    page(c, FULL, H)
    from_file = {r["forcer"]: tuple(float(r[k]) for k in ("mean_W_per_m2", "low_W_per_m2", "high_W_per_m2")) for r in rows("E2/climate-indicators/extract/forcing-2025.csv")}
    ROWS = (("co2", "carbon dioxide", STUFF), ("ch4", "methane", STUFF), ("n2o", "nitrous oxide", STUFF), ("halogenated", "CFCs, HFCs and others", STUFF), ("ozone", "ozone", STUFF),
            ("aerosol_radiation", "haze, by its light", AIR), ("aerosol_cloud", "haze, by the clouds", AIR), ("people", "all together", INK))
    p = Plot(c, (4.3, 1.25, 12.9, 8.2), (-1.5, 4), (0, 8.4))
    p.axes(range(-1, 5), xlabel="forcing in 2025 against 1750, in W/m²", left=False)
    c.segment(p.at(0, 0), p.at(0, 8.4), width=0.8)
    for k, (key, said, color) in enumerate(ROWS):
        y = 7.8 - k - (0.3 if key == "people" else 0)
        m, a, b = from_file[key]
        c.polygon([p.at(0, y - 0.3), p.at(m, y - 0.3), p.at(m, y + 0.3), p.at(0, y + 0.3)], fill=tint(color, 0.45), color=color, width=0.9)
        c.segment(p.at(a, y), p.at(b, y), width=1.3)
        for v in (a, b):
            c.segment(p.at(v, y - 0.14), p.at(v, y + 0.14), width=1.3)
        words(c, 0.15, p.at(0, y)[1], said, color, pos="right")
        p.text(max(b, 0) + 0.12, y, f"{m:.2f}" if m > 0 else rf"$-${-m:.2f}", pos="right", size=FINE)
    c.segment((0.15, p.at(0, 1.05)[1]), (12.9, p.at(0, 1.05)[1]), color="muted", width=0.6)
