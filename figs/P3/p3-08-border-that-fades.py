"""P3, Chapter 8, fig:fug-border. A closed tube with the critical volume at three temperatures."""

from _p3_08 import CRITICAL, GLASS, HEAT, boil, page, rect, tint, words

from chb.figlib import FULL, figure

M = 44.01


def shade(density):
    """The colour of a form: from white at zero to the colour of the liquid at 900 g/L."""
    return tint("#5B94CF", 1 - 0.75 * density / 900)


@figure("p3-08-border-that-fades", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three closed tubes. At 29.0 degrees a border stands near the middle between a dense and a thin form, 0.63 and 0.31 kg/L. At 30.5 degrees the two shades are closer, "
            "0.57 and 0.37 kg/L, and the border is faint. At 31.5 degrees the whole tube has one shade, 0.47 kg/L.")
def fades(c):
    page(c, FULL, 2.9)
    vc = CRITICAL["CO2"][2]
    for x, t in ((2.5, 29.0), (6.73, 30.5), (10.96, 31.5)):
        y0, y1, w = 1.75, 6.3, 1.5
        T = t + 273.15
        words(c, x, 6.95, f"${t:.1f}$ °C", HEAT)
        if T < CRITICAL["CO2"][0]:
            p, vl, vg = boil(T)
            assert p > 70
            share = (vg - vc) / (vg - vl) * vl / vc
            d = M / vl, M / vg
            z = y0 + share * (y1 - y0)
            rect(c, x - w / 2, y0, x + w / 2, z, shade(d[0]), None)
            rect(c, x - w / 2, z, x + w / 2, y1, shade(d[1]), None)
            c.segment((x - w / 2, z), (x + w / 2, z), color="ink" if t < 30 else "#6B8FB5", width=1.2 if t < 30 else 0.8)
            for y, q in ((1.15, d[0]), (0.65, d[1])):
                words(c, x, y, ("dense " if y > 1 else "thin ") + f"${q / 1000:.2f}$ kg/L")
        else:
            rect(c, x - w / 2, y0, x + w / 2, y1, shade(M / vc), None)
            words(c, x, 1.15, f"all ${M / vc / 1000:.2f}$ kg/L")
        c.rounded_rect(x - w / 2 - 0.22, y0 - 0.2, x + w / 2 + 0.22, y1 + 0.2, 0.3, color=GLASS, width=1.2)
        rect(c, x - w / 2, y0, x + w / 2, y1, None, GLASS, 0.8)
    for x in (4.3, 8.55):
        c.arrow((x, 4.0), (x + 0.65, 4.0), color="ink", width=1.2)
