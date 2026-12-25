"""P5, Chapter 8, fig:fcp-iodine. The measured spectrum of iodine vapour from 580 to 500 nm, with the numbers of the row."""

from _p5_08 import FULL, GREY, JUMP, Frame, W, above, axes, colours, figure, page, say, says
from _p5_iodine import bands, seen

H = 3.3


@figure("p5-08-iodine-measured", size=(FULL, H), kind="spectrum",
        alt="The measured absorption of iodine vapour from 580 to 500 nanometres, with the energy growing to the right. A row of about thirty bands climbs to a top near 533 nanometres and falls again. On the left the bands stand 95 per centimetre apart with smaller ones between them, on the right they crowd together until about 508 nanometres. The bands carry the numbers 18, 20, 25, 30, 35, 40, 45 and 50.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (1e7 / 580, 1e7 / 500), (0, 5), (1.0, 1.45, 13.1, 7.3))
    nm, s = seen(500, 580)
    c.path([f(1e7 / a, 1e18 * b) for a, b in zip(nm[::-1], s[::-1], strict=True)], width=0.8)
    axes(c, f, (17500, 18000, 18500, 19000, 19500, 20000), (0, 1, 2, 3, 4, 5))
    colours(c, f, 1.25, 1.42)
    above(c, f, (580, 560, 540, 520, 500))
    for v, (k, h) in bands(0, True).items():
        if v in (18, 20, 25, 30, 35, 40, 45, 50):
            c.segment(f(k, 1e18 * h + 0.08), f(k, 1e18 * h + 0.3), color=JUMP, width=0.9)
            say(c, *(f(k, 1e18 * h + 0.3) + (0, 0.2)), str(v), pos="center", color=JUMP)
    say(c, 1.35, float(f(0, 2.35)[1]), "$v'$ is", color=JUMP)
    say(c, 1.05, 0.35, "absorption cross-section in 10⁻¹⁸ cm²", color="mutedtext")
    say(c, 13.1, 0.72, "wavenumber in cm⁻¹", pos="left", color="mutedtext")
    says(c, W - 0.36, 0.3, "measured at 295 K")
    c.arrow((9.0, 6.75), (11.0, 6.75), color=GREY, width=1.0)
    say(c, 11.1, 6.75, "more energy", color=GREY)
