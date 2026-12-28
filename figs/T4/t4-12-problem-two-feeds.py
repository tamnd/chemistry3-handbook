"""T4, Chapter 12, exercises. Where the carbon is at equilibrium when both reactions run, for four feeds."""

from _t4_12 import CO2_INK, CO_INK, FULL, METAL, both, figure, page, plot, rect, says, tint, words

H = 2.75
FEEDS = (0, 10, 70, 100)
END = {f: tuple(100 * n for n in both(250, 50, 1 - f / 100, f / 100, 2 + f / 100)) for f in FEEDS}
assert [tuple(round(n, 1) for n in END[f]) for f in FEEDS] == [(51.9, 0, 48.1), (49.8, 0.3, 40.5), (26.3, 10.1, 13.8), (16.3, 24.6, 8.3)]
INK = {"methanol": ("#1D4ED8", 0.35), "monoxide": (CO_INK, 0.6), "dioxide": (CO2_INK, 0.8)}


@figure("t4-12-problem-two-feeds", size=(FULL, H), kind="graph",
        alt="Four columns of the same height for 100 carbon atoms, with 0, 10, 70 and 100 percent of carbon dioxide in the feed. The part that is methanol at the end shrinks from 52 to 50, 26 and 16. The part that is monoxide is 48, 41, 14 and 8. The rest is dioxide: 0, 10, 60 and 75.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 10.4, 5.7), (0, 4), (0, 100), (), (0, 20, 40, 60, 80, 100), "percent of dioxide in the feed", "of 100 carbon atoms")
    for k, f in enumerate(FEEDS):
        methanol, _, co = END[f]
        low = 0
        for name, n in (("methanol", methanol), ("monoxide", co), ("dioxide", 100 - methanol - co)):
            if n < 0.05:
                continue
            ink, light = INK[name]
            (x0, y0), (x1, y1) = at(k + 0.2, low), at(k + 0.8, low + n)
            rect(c, x0, y0, x1, y1, colour=ink, fill=tint(ink, light))
            words(c, (x0 + x1) / 2, (y0 + y1) / 2, f"{n:.0f}", colour="ink")
            low += n
        words(c, at(k + 0.5, 0)[0], 0.92, str(f))
    for (name, (ink, light)), y in zip(INK.items(), (2.0, 3.4, 4.8)):
        rect(c, 10.8, y - 0.18, 11.16, y + 0.18, colour=ink, fill=tint(ink, light))
        words(c, 11.35, y, name, pos="right")
    says(c, 13.3, 6.6, r"computed for 250 °C and 50 bar")
