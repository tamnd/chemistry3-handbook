"""I2, Chapter 5, fig:hue-distance. Gap against distance for three stones, measured and computed in two ways."""

from _i2_05 import GREY, digits, page
from _i2_numbers import STONES
from chb.figlib import FULL, figure

COLOURS = "real"
HUE = {"ruby": "#BE123C", "spinel": "#B45309", "emerald": "#15803D"}


@figure("i2-05-same-distance-two-colours", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left: the measured gap against the distance from chromium to oxygen, with bars for an uncertainty of 1 pm. Ruby 196.5 pm and 18,070; spinel 198 pm and 18,520; emerald 197 to 197.5 pm and "
            "16,130. The three distances are nearly the same and the gaps are not. Right: for each stone three points: measured, computed for the six oxygen atoms alone, "
            "and computed with the ions round them. With the oxygen only, all three lie near 16,000. With the ions, ruby and spinel go up and emerald stays.")
def same_distance_two_colours(c):
    page(c, FULL, 2.9)
    y = lambda v: 1.5 + 4.7 * (v - 15000) / 5500
    x = lambda pm: 1.6 + 3.6 * (pm - 195) / 5
    for v in range(15000, 20001, 1000):
        c.segment((1.6, y(v)), (5.4, y(v)), color="light", width=0.7)
        c.segment((6.9, y(v)), (13.1, y(v)), color="light", width=0.7)
        c.text((1.45, y(v)), r"\strut " + digits(v), pos="left", gap=0)
    for pm in range(195, 201):
        c.segment((x(pm), 1.5), (x(pm), 1.4), width=0.9)
    for pm in (195, 197, 199):
        c.text((x(pm), 1.08), r"\strut " + str(pm), gap=0)
    c.segment((1.6, 1.5), (5.4, 1.5), width=1.0)
    c.segment((6.9, 1.5), (13.1, 1.5), width=1.0)
    c.text((3.5, 0.45), r"\strut Cr to O in pm", gap=0, color="muted")
    c.text((3.5, 6.85), r"\strut measured gap, cm$^{-1}$", gap=0, color="muted")
    for name, (_, pm, gap, alone, field) in STONES.items():
        hue, at = HUE[name], sum(pm) / len(pm)
        c.segment((x(at - 1), y(gap)), (x(at + 1), y(gap)), color=hue, width=1.2)
        c.circle((x(at), y(gap)), 0.12, fill=hue, color=hue)
        c.text((x(at), y(gap) + (-0.36 if name == "ruby" else 0.36)), r"\strut " + name, gap=0, color=hue)
        middle = {"ruby": 7.95, "spinel": 10.0, "emerald": 12.05}[name]
        c.text((middle, 1.08), r"\strut " + name, gap=0, color=hue)
        for dx, v, look in ((-0.55, gap, "full"), (0.0, alone, "open"), (0.55, field, "square")):
            q = (middle + dx, y(v))
            if look == "square":
                c.polygon([(q[0] - 0.12, q[1] - 0.12), (q[0] + 0.12, q[1] - 0.12), (q[0] + 0.12, q[1] + 0.12), (q[0] - 0.12, q[1] + 0.12)], fill="white", color=hue, width=1.6)
            else:
                c.circle(q, 0.12, fill=hue if look == "full" else "white", color=hue, width=1.6)
        c.arrow((middle + 0.15, y(alone) + (0.12 if field > alone else -0.05)), (middle + 0.45, y(field) - (0.2 if field > alone else -0.1)), color=GREY, width=0.9)
    c.text((10.0, 6.85), r"\strut dot: measured, ring: only six O, square: with the ions", gap=0, color="muted", size="footnotesize")
    c.text((10.0, 0.45), r"\strut computed for spinel at 199.5 pm", gap=0, color="muted")
