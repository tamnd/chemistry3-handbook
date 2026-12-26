"""P5, Chapter 10, fig:wid-hot-heavy. The width by motion for four gases and two temperatures."""

from _p5_10 import FLY, FULL, GREY, W, figure, page, rect, say, says, table, tint, width_of_motion

H = 2.5
GASES = ((r"methane, CH$_4$", 16.0, 3019), (r"carbon monoxide, CO", 28.0, 2143), (r"hydrogen chloride, HCl", 36.5, 2886), (r"carbon dioxide, CO$_2$", 44.0, 2349))


@figure("p5-10-hot-heavy-light", size=(FULL, H), kind="drawing",
        alt="Four gases with their mass, one line and its width by motion at 298 and 1000 kelvin. Methane 16, 3019, 0.0093 and 0.0171. Carbon monoxide 28, 2143, 0.0050 and 0.0092. Hydrogen chloride 36.5, 2886, 0.0060 and 0.0109. Carbon dioxide 44, 2349, 0.0044 and 0.0080.")
def draw(c):
    page(c, FULL, H)
    ws = (4.3, 1.4, 1.9, 2.75, 2.75)
    rows = [["gas", ["mass,", "g/mol"], ["line,", "cm⁻¹"], ["width at", "298 K, cm⁻¹"], ["width at", "1000 K, cm⁻¹"]]]
    for name, m, place in GASES:
        rows.append([name, f"{m:g}", str(place), f"{width_of_motion(place, m, 298):.4f}", f"{width_of_motion(place, m, 1000):.4f}"])
    mids = table(c, 0.15, 6.1, ws, rows, h=[1.1] + [0.98] * 4, align="lrrrr")
    for y, (_, m, place) in zip(mids[1:], GASES, strict=True):
        for x, T in ((0.15 + sum(ws[:3]), 298), (0.15 + sum(ws[:4]), 1000)):
            w = width_of_motion(place, m, T) / 0.0171 * 2.5
            rect(c, x + 2.6 - w, y - 0.43, x + 2.6, y - 0.31, None, FLY if T == 298 else "#93B4F5", 0)
    says(c, W - 0.2, 0.22, "calculated, the bars show the same numbers")
