"""M3, Chapter 12, opening. One material as a paddle, as threads in a cut and as two equations."""

# names
from _m3 import COMPOSITE, page, rect, soft, words
from _m3_12 import CARBON, cut, thread

from chb.figlib import FILL, FULL, MAIN, figure, tint
# end

H = 2.7


@figure("m3-12-three-views-fibre-in-resin", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three columns. What you see: a paddle, dark and slim. What the microscope sees: round dark threads, cut across, close together in a pale resin, with a scale of 20 micrometres. What you write: the two limits of the modulus, side by side as a sum and in a row as a sum of quotients.")
def views(c):
    page(c, FULL, H)
    s = 2.54 * FULL / 3
    for k, head in enumerate(("What you see", "What a microscope sees", "What you write")):
        words(c, s * (k + 0.5), 6.45, rf"\textbf{{{head}}}")
        if k:
            c.segment((s * k, 0.3), (s * k, 6.15), color="light", width=0.8)
    # the paddle, on end
    x = s / 2
    c.path(soft([(x - 0.11, 2.75), (x - 0.62, 2.45), (x - 0.62, 1.25), (x - 0.3, 0.95), (x + 0.3, 0.95), (x + 0.62, 1.25), (x + 0.62, 2.45), (x + 0.11, 2.75)]), closed=True, color=CARBON, width=1.3,
           fill=tint(CARBON, 0.45), layer=FILL)
    rect(c, x - 0.1, 1.5, x + 0.1, 5.55, colour=CARBON, width=1.0, fill=tint(CARBON, 0.3), layer=MAIN)
    c.rounded_rect(x - 0.42, 5.45, x + 0.42, 5.72, 0.1, color=CARBON, width=1.0, fill=tint(CARBON, 0.2), layer=MAIN)
    words(c, x, 0.5, "a paddle", colour="mutedtext")
    b = (s + 0.75, 1.55, 2 * s - 0.75, 5.55)
    cut(c, b, 0.235, 0.6, 3, colour=CARBON)
    # the thread is 7 micrometres thick, so 0.47 cm are 7 micrometres
    u = 20 / 7 * 0.47
    c.segment((b[0], 1.2), (b[0] + u, 1.2), color="ink", width=2.2)
    words(c, b[0] + u + 0.15, 1.2, r"20\,\textmu m", pos="right")
    words(c, 1.5 * s, 0.5, "threads in resin, cut across", colour="mutedtext")
    x = 2.5 * s
    words(c, x, 5.35, "side by side", colour=COMPOSITE)
    words(c, x, 4.55, r"$E_\parallel = V_\mathrm{f}E_\mathrm{f} + V_\mathrm{m}E_\mathrm{m}$")
    words(c, x, 3.4, "in a row", colour=COMPOSITE)
    words(c, x, 2.4, r"$\dfrac{1}{E_\perp} = \dfrac{V_\mathrm{f}}{E_\mathrm{f}} + \dfrac{V_\mathrm{m}}{E_\mathrm{m}}$")
    words(c, x, 1.2, r"$V_\mathrm{m} = 1 - V_\mathrm{f}$")
    words(c, x, 0.5, "two limits", colour="mutedtext")
