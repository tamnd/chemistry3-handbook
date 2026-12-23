"""P4, Chapter 12, fig:cro-calculator. Three settings of interactive/limit-calculator with 1 mmol/L of the partner."""

from _p4_12 import FULL, WAY, bar, card, frame, limit, lines, page, viscosity

from chb.figlib import figure

SETTINGS = (("water", "25 °C", limit(viscosity(25))), ("water", "60 °C", limit(viscosity(60), 60)), ("olive oil", "25 °C", limit(56e-3)))


@figure("p4-12-limit-calculator", size=(FULL, 2.75), kind="graph",
        alt="Three bars for the limit. Water at 25 °C has 7.4 and water at 60 °C has 15.8 times ten to the ninth litres per mole and second. The bar of "
            "olive oil, 0.12, is a thin line on the axis. Below stand the mean lives of A: 0.13 microseconds, 0.063 microseconds and 8.5 microseconds.")
def settings(c):
    page(c, FULL, 2.75)
    f = frame(c, (0, 3), (0, 20), (2.1, 2.35, 12.9, 6.2))
    f.axes("", r"k_\mathrm{D}", "", r"10^{9}\,\mathrm{L/(mol\,s)}", xticks=(), yticks=(0, 5, 10, 15, 20))
    lives = [1e6 / (k * 1e-3) for *_, k in SETTINGS]
    assert [f"{v:.2g}" for v in lives] == ["0.13", "0.063", "8.5"], lives
    c.text((0.1, 1.95), "liquid", pos="right", gap=0, color="muted")
    c.text((0.1, 0.55), "mean life", pos="right", gap=0, color="muted")
    for i, ((name, warm, k), life) in enumerate(zip(SETTINGS, lives, strict=True)):
        x = i + 0.5
        bar(c, *f(x - 0.22, 0), *f(x + 0.22, k / 1e9), WAY)
        c.label(tuple(f(x, k / 1e9)), f"{k / 1e9:.2g}" if k < 1e9 else f"{k / 1e9:.1f}", pos="above", gap=3)
        lines(c, f(x, 0)[0], 1.95, name, warm)
        card(c, f(x, 0)[0] - 1.05, 0.2, f(x, 0)[0] + 1.05, 0.9)
        c.label((f(x, 0)[0], 0.55), f"{life:.2g}" + r"\ \text{µs}", pos="center")
