"""M3, Chapter 9, fig:lum-summary. The chapter on one page: five cards."""

import math

from _m3_09 import (
    BACK,
    CERAMIC,
    ELECTRON,
    FILL,
    GLASS,
    GREEN,
    GREY,
    MARK,
    METAL,
    PULL,
    SUN,
    VIOLET,
    WARM,
    grains,
    page,
    panel,
    ray,
    rect,
    shrink,
    tint,
    to,
    words,
)

from chb.figlib import FULL, figure

H = 3.5
COLOURS = "real"


@figure("m3-09-summary-light", size=(FULL, H), kind="drawing",
        alt="Five cards. Lean: an electron cloud moved against its nucleus by a wave. Faces: many grains throw the light back, and it is white. A thread: a ray that turns back again and again in a core. Free electrons: a film "
            "that lets visible light pass and throws heat back. Later: a trap below a band, and light that comes out afterwards.")
def summary(c):
    page(c, FULL, H)
    w = 4.2
    cards = [(0.2, 4.6, "electrons lean", "how much, says the index"), (4.63, 4.6, "faces throw back", "many faces make white"), (9.06, 4.6, "a thread keeps light", "2 percent after 100 km"),
             (2.4, 0.2, "free electrons", "a mirror only for warmth"), (6.85, 0.2, "light comes back later", "with less energy each")]
    for x, y, a, b in cards:
        panel(c, x, y, x + w, y + 4.1, a, (CERAMIC, GREY, PULL, METAL, GREEN)[cards.index((x, y, a, b))])
        words(c, x + w / 2, y + 0.4, b, colour="mutedtext")
    # lean
    x, y = 0.2, 4.6
    c.path([(x + 0.3 + 3.6 * i / 80, y + 2.1 + 0.85 * math.sin(2 * math.pi * 1.5 * i / 80)) for i in range(81)], color=SUN, width=2.0)
    for u, s in ((0.9, 1), (2.1, -1), (3.3, 1)):
        c.circle((x + u, y + 2.1 - 0.17 * s), 0.36, color=ELECTRON, width=0.9, fill=tint(ELECTRON, 0.7), layer=FILL)
        c.circle((x + u, y + 2.1), 0.08, color="#7F1D1D", width=0.6, fill="#DC2626", layer=MARK)
    # faces
    x = 4.63
    for cell in grains(x + 0.5, y + 0.85, x + 3.7, y + 2.35, 0.42, 5):
        c.polygon(shrink(cell, 0.14), color="#9CA3AF", width=0.6, fill="#FFFFFF", layer=FILL)
    ray(c, [(x + 1.7, y + 3.4), (x + 1.8, y + 2.2)], width=2.4, tip=False)
    for d in (30, 65, 110, 150):
        ray(c, [to((x + 1.85, y + 2.1), d, 0.2), to((x + 1.85, y + 2.1), d, 1.25)], width=1.3)
    # thread
    x = 9.06
    rect(c, x + 0.3, y + 1.0, x + 3.9, y + 3.0, colour="#5B8FA3", width=0.8, fill="#DDEBF0", layer=BACK)
    rect(c, x + 0.3, y + 1.55, x + 3.9, y + 2.45, colour="#5B8FA3", width=0.8, fill="#A9D3E3", layer=BACK)
    ray(c, [(x + 0.3, y + 1.8), (x + 1.0, y + 2.43), (x + 1.95, y + 1.57), (x + 2.9, y + 2.43), (x + 3.7, y + 1.7)], colour="#D97706", width=2.0)
    # free electrons
    x, y = 2.4, 0.2
    rect(c, x + 1.9, y + 0.85, x + 2.3, y + 3.3, colour="#5B8FA3", width=0.9, fill=GLASS, layer=BACK)
    rect(c, x + 1.76, y + 0.85, x + 1.9, y + 3.3, colour=METAL, width=0.6, fill="#9CA3AF", layer=FILL)
    ray(c, [(x + 0.3, y + 2.85), (x + 3.9, y + 2.85)], width=2.2)
    ray(c, [(x + 0.3, y + 1.95), (x + 1.7, y + 1.6), (x + 0.3, y + 1.2)], colour=WARM, width=2.2)
    words(c, x + 3.1, y + 2.45, "visible")
    words(c, x + 3.1, y + 1.6, "warmth")
    # later
    x = 6.85
    for k in range(3):
        c.segment((x + 0.3, y + 3.0 + 0.12 * k), (x + 3.9, y + 3.0 + 0.12 * k), color="muted", width=0.8)
        c.segment((x + 0.3, y + 0.8 + 0.09 * k), (x + 3.9, y + 0.8 + 0.09 * k), color="ink", width=1.4)
    c.segment((x + 1.5, y + 2.45), (x + 2.6, y + 2.45), color=CERAMIC, width=2.2)
    c.circle((x + 2.05, y + 2.56), 0.1, color="#FFFFFF", width=0.6, fill=ELECTRON, layer=MARK)
    ray(c, [(x + 0.8, y + 1.0), (x + 0.8, y + 2.98)], colour=VIOLET, width=2.2)
    ray(c, [(x + 3.3, y + 2.98), (x + 3.3, y + 1.0)], colour=GREEN, width=2.2)
    words(c, x + 2.05, y + 1.95, "it waits")
