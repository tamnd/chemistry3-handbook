"""P4, Chapter 8, fig:pas-height-time-slider. The still picture of interactive/height-time-slider: the half-life against the height at three temperatures."""

from _p4_08 import BACK, FULL, INK, PASS, SMALL, USED, card, constant, frame, lines, math, page, text, tint

from chb.figlib import figure

H = 3.0
YEAR = 365.25 * 86400
TEMPS = ((0, USED, "0\\,°C"), (25, INK, "25\\,°C"), (100, BACK, "100\\,°C"))
TICKS = ((1e-3, "1 ms"), (1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (YEAR, "1 year"), (100 * YEAR, "100 years"))
G = 95


def half(g, t):
    """The logarithm of the half-life in seconds."""
    return math.log10(math.log(2) / constant(g, t + 273.15))


READ = [10 ** half(G, t) for t, _, _ in TEMPS]
assert [f"{v:.2g}" for v in (READ[0] / 86400, READ[1] / 3600, READ[2])] == ["2.1", "1.4", "1.8"]


@figure("p4-08-height-time-slider", size=(FULL, H), kind="graph",
        alt="The half-life on a logarithmic scale against the height from 60 to 120 kilojoules per mole. Three rising lines, for 0, 25 and 100 degrees. A dashed line at 95 kilojoules per mole "
            "meets them at 2.1 days, 1.4 hours and 1.8 seconds.")
def slider(c):
    page(c, FULL, H)
    f = frame(c, (60, 120), (-3.4, 10.2), (1.75, 0.95, 9.0, 6.75))
    f.axes(r"\Delta G^\ddagger", "", r"\mathrm{kJ/mol}", "", xticks=range(60, 121, 10), yticks=[math.log10(t) for t, _ in TICKS], yticklabels=[rf"\text{{{n}}}" for _, n in TICKS], over=0.2)
    text(c, 1.75, 7.2, "half-life", "ink", "right", gap=0)
    for t, k, name in TEMPS:
        a, b = max(60, next(g for g in range(40, 120) if half(g, t) > -3.4)), min(120, next((g for g in range(60, 200) if half(g, t) > 10.2), 120))
        f.curve(lambda g, t=t: half(g, t), a, b, color=k, width=1.7)
    c.segment(f(G, -3.4), f(G, 10.2), color=PASS, width=1.0, dash="dashed")
    for t, k, _ in TEMPS:
        c.circle(f(G, half(G, t)), 0.1, n=30, color=k, fill=k)
    for (t, k, name), g in zip(TEMPS, (75, 85.5, 111), strict=True):
        c.text(f(g, half(g, t)), name.replace("\\\\", "\\"), pos="above left" if t < 100 else "below right", gap=4, color=k)
    card(c, 10.35, 1.6, 13.4, 6.4, color=PASS, fill=tint(PASS, 0.95))
    text(c, 11.88, 5.95, f"${G}$ kJ/mol", PASS)
    for i, ((t, k, name), v) in enumerate(zip(TEMPS, ("2.1 days", "1.4 hours", "1.8 seconds"), strict=True)):
        text(c, 11.88, 5.1 - 1.2 * i, name.replace("\\\\", "\\"), k, size=SMALL)
        text(c, 11.88, 4.65 - 1.2 * i, v, k)
