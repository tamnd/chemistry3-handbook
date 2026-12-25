"""I2, Chapter 7, fig:hmp-hydrates. The distances of six water in five salts of one family."""

from _i2_07 import HUE, SALT, d, frame, page, say
from chb.figlib import FULL, figure


@figure("i2-07-row-of-hydrates", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Distances from metal to water oxygen in five salts of one family. Manganese 215.0, 219.3, 220.0; iron 208.7, 213.5, 215.5; cobalt 206.4, 210.0, 210.4; nickel 204.0, 206.6, 206.7; copper 196.6, 208.6, 220.0 pm. The bar of copper is "
            "four times as long as the one of cobalt or more.")
def row_of_hydrates(c):
    page(c, FULL, 2.85)
    g = frame(c, (4.4, 9.6), (192, 224), (1.5, 1.25, 13.2, 6.6))
    for y in (195, 200, 205, 210, 215, 220):
        c.segment(g(4.4, y), g(9.6, y), color="light", width=0.6)
    g.axes("", "", xticks=(), yticks=(195, 200, 205, 210, 215, 220), over=0.0, grid=False)
    for metal, far in SALT.items():
        n = d(metal)
        x = g(n, 200)[0]
        c.segment((x, g(n, min(far))[1]), (x, g(n, max(far))[1]), color=HUE[metal], width=5.0)
        last = None
        for v in sorted(far):
            y = g(n, v)[1]
            c.circle((x, y), 0.11, fill="white", color=HUE[metal], width=1.5)
            at = y if last is None or y - last > 0.42 else last + 0.42
            say(c, x + 0.25, at, f"{v:.1f}", pos="right", small=True)
            last = at
        say(c, x, 0.85, {"Mn": "manganese", "Fe": "iron", "Co": "cobalt", "Ni": "nickel", "Cu": "copper"}[metal], hue=HUE[metal], bold=metal == "Cu")
        say(c, x, 0.35, f"{max(far) - min(far):.1f}", small=True, hue="muted")
    say(c, 0.1, 7.0, "from metal to water oxygen, in pm, two of each", pos="right", hue="muted")
    say(c, 0.1, 0.35, "spread, pm", pos="right", hue="muted", small=True)
