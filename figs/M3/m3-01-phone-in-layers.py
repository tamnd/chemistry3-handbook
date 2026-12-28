"""M3, Chapter 1, Section 2. A phone lifted into its layers."""

# names
from _m3 import CERAMIC, COMPOSITE, GREY, METAL, POLYMER, line, page, says, words

from chb.figlib import FULL, MAIN, figure, tint
# end

H = 3.55
LAYERS = (("cover glass", "glass: clear, harder than a key", CERAMIC, "#E8F1F8"), ("film that feels a finger", "indium tin oxide: clear, and it conducts", CERAMIC, "#F6E3C8"),
          ("screen with its lights", "gallium in the lamps behind it", GREY, "#C7D2FE"), ("frame", "an alloy of aluminium: light, does not stay bent", METAL, None),
          ("board with chips and capacitors", "copper and silicon, tantalum in capacitors", COMPOSITE, "#BBF7D0"), ("cell, speaker and motor", "lithium and graphite; rare earths; tungsten", METAL, "#E5E7EB"),
          ("back", "glass or plastic: lets radio waves through", POLYMER, "#D1FAE5"))


def plate(c, x, y, colour, fill, w=3.3, b=1.35, d=0.75):
    """A level plate seen from above and from the side, with the left front corner at (x, y)."""
    pts = [(x, y), (x + w, y), (x + w + b, y + d), (x + b, y + d)]
    c.path([(x, y - 0.09), (x + w, y - 0.09), (x + w + b, y + d - 0.09), (x + w + b, y + d), (x + w, y), (x, y)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.4), layer=MAIN)
    c.path(pts, closed=True, color=colour, width=1.0, fill=fill or "#ffffff", layer=MAIN)
    return lambda u, v: (x + w * u + b * v, y + d * v)


@figure("m3-01-phone-in-layers", size=(FULL, H), kind="drawing",
        alt="Seven level plates one above the other, each with its name and a substance: cover glass, film that feels a finger, screen, frame, board with chips, cell with speaker and motor, and the back.")
def draw(c):
    page(c, FULL, H)
    for k in reversed(range(7)):
        name, what, colour, fill = LAYERS[k]
        y = 7.65 - 1.12 * k
        on = plate(c, 0.35, y, colour, fill)
        if k == 3:
            c.path([on(0.08, 0.12), on(0.92, 0.12), on(0.92, 0.88), on(0.08, 0.88)], closed=True, color=colour, width=0.9, fill="#ffffff")
            c.path([on(0.0, 0.0), on(1, 0), on(1, 1), on(0, 1)], closed=True, color=colour, width=1.0)
        if k == 2:
            for i in range(6):
                for j in range(3):
                    c.polygon([on(0.08 + 0.145 * i, 0.15 + 0.27 * j), on(0.19 + 0.145 * i, 0.15 + 0.27 * j), on(0.19 + 0.145 * i, 0.32 + 0.27 * j), on(0.08 + 0.145 * i, 0.32 + 0.27 * j)],
                              fill="#818CF8", color=None, width=0)
        if k == 4:
            for u, v, a, b in ((0.1, 0.45, 0.2, 0.4), (0.42, 0.2, 0.3, 0.55), (0.82, 0.5, 0.1, 0.3)):
                c.polygon([on(u, v), on(u + a, v), on(u + a, v + b), on(u, v + b)], fill="#374151", color="#111827", width=0.5)
            for u in (0.12, 0.2, 0.28, 0.8, 0.88):
                c.polygon([on(u, 0.12), on(u + 0.04, 0.12), on(u + 0.04, 0.26), on(u, 0.26)], fill="#F59E0B", color="#92400E", width=0.4)
        if k == 5:
            c.polygon([on(0.08, 0.15), on(0.62, 0.15), on(0.62, 0.85), on(0.08, 0.85)], fill="#9CA3AF", color="#374151", width=0.7)
            c.polygon([on(0.72, 0.15), on(0.92, 0.15), on(0.92, 0.42), on(0.72, 0.42)], fill="#374151", color="#111827", width=0.6)
            c.polygon([on(0.72, 0.58), on(0.92, 0.58), on(0.92, 0.85), on(0.72, 0.85)], fill="#78716C", color="#111827", width=0.6)
        if k == 1:
            for u in (0.15, 0.32, 0.5, 0.68, 0.85):
                c.segment(on(u, 0.06), on(u, 0.94), color=CERAMIC, width=0.5)
        words(c, 5.6, y + 0.36, [rf"\textbf{{{name}}}", what], pos="right", gap=0, line=0.38)
        c.segment((5.05, y + 0.36), (5.5, y + 0.36), color="light", width=0.8)
    says(c, 13.35, 0.2, "drawn, order and sizes ours")
