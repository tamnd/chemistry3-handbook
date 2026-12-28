"""E3, Chapter 9, fig:nos-amount. Six substances of one coffee by their amounts and by their odour activity values."""

from _e3_09 import FULL, GREY, NERVE, SMELL, figure, page, table, tint, words

NAMES = ("furfuryl alcohol", "gamma-butyrolactone", "furfural", "4-vinylguaiacol", "furaneol", "guaiacol")


@figure("e3-09-amount-is-not-smell", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars for six substances. The amounts at the left fall from 59 to 1.1 milligrams per kilogram. The odour activity values at the "
            "right are 31, 3.1, 15, 760, 176 and 57, so the substances with small amounts have the long bars.")
def amount(c):
    page(c, FULL, 2.7)
    rows = {r["name"]: r for r in table("coffee")}
    values = [(n, rows[n]["amount"], rows[n]["amount"] / rows[n]["threshold"]) for n in NAMES]
    assert [v[1] for v in values] == sorted((v[1] for v in values), reverse=True)
    words(c, 4.55, 6.45, "amount in mg/kg", "left", NERVE)
    words(c, 8.45, 6.45, "odour activity value", "right", SMELL)
    for k, (name, a, v) in enumerate(values):
        y = 5.6 - 1.0 * k
        words(c, 6.5, y, name.replace("gamma", "γ"), color="ink")
        c.polygon([(4.75, y - 0.27), (4.75, y + 0.27), (4.75 - 3.6 * a / 59, y + 0.27), (4.75 - 3.6 * a / 59, y - 0.27)], fill=tint(NERVE, 0.55), color=NERVE, width=1.0)
        words(c, 4.75 - 3.6 * a / 59 - 0.15, y, f"{a:.0f}" if a > 10 else f"{a:.1f}", "left", GREY)
        w = 3.9 * v / 760
        c.polygon([(8.25, y - 0.27), (8.25, y + 0.27), (8.25 + w, y + 0.27), (8.25 + w, y - 0.27)], fill=tint(SMELL, 0.55), color=SMELL, width=1.0)
        words(c, 8.25 + w + 0.15, y, f"{v:.0f}" if v > 10 else f"{v:.1f}", "right", GREY)
