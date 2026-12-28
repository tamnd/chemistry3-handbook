"""E3, Chapter 4, fig:egg-error-seals. An invented bar for a seal, crossed out, and the two losses that were measured."""

from _e3_04 import FULL, GREY, INK, PROTEIN, Plot, cross, figure, hook, page, tint, words


@figure("e3-04-error-searing-seals", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two bar graphs of the juice lost in percent, without a sear and with one. Left, crossed out and marked as invented, the "
            "bar without a sear is high and the bar with a sear is nearly zero. Right, with a hook, both bars have the same "
            "height, 24 percent.")
def seals(c):
    page(c, FULL, 2.8)
    for k, (title, values) in enumerate((("invented", (23.7, 3)), ("measured", (23.7, 23.8)))):
        p = Plot(c, (1.0 + 6.8 * k, 1.0, 6.3 + 6.8 * k, 5.4), (0, 10), (0, 30))
        p.axes((), (0, 10, 20, 30), ylabel="mass lost / percent")
        for x, v, name in zip((2.7, 7.3), values, ("no sear", "with a sear"), strict=True):
            (x0, y0), (x1, y1) = p.at(x - 1.5, 0), p.at(x + 1.5, v)
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=INK if k else GREY, fill=tint(PROTEIN, 0.55) if k else "white", width=1.1, dash="solid" if k else "dashed")
            words(c, (x0 + x1) / 2, 0.55, name)
            if k:
                p.text(x, v + 2.2, f"{v}")
        words(c, 4.0 + 6.8 * k, 6.75, title, color="mutedtext" if not k else INK)
    cross(c, 5.9, 6.6)
    hook(c, 12.7, 6.6)
