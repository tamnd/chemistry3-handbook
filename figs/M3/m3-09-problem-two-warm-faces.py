"""M3, Chapter 9, fig:lum-problem-faces. Radiation between two faces, to and fro."""

from _m3_09 import BACK, CRACK, page, ray, rect, words

from chb.figlib import FULL, figure

H = 2.7
COLOURS = "real"
KEEP = 0.62                                                 # drawn: the share that is thrown back at each face


@figure("m3-09-problem-two-warm-faces", size=(FULL, H), kind="drawing",
        alt="Two upright faces opposite each other, the left one warm, with emissivity 1, the right one cooler, with emissivity 2. A thick ray starts at the left face, goes to the right face, comes back thinner, goes again thinner "
            "still, and so on downwards. At each meeting a short arrow leads into the face: a part that is taken.")
def faces(c):
    page(c, FULL, H)
    a, b = 2.9, 10.5
    rect(c, a - 1.3, 0.7, a, 6.0, colour="#B45309", width=1.2, fill="#F6D9C2", layer=BACK)
    rect(c, b, 0.7, b + 1.3, 6.0, colour="#1D4ED8", width=1.2, fill="#D5E1F5", layer=BACK)
    words(c, a - 0.65, 6.4, r"$\epsilon_1,\ T_1$")
    words(c, b + 0.65, 6.4, r"$\epsilon_2,\ T_2$")
    y, w = 5.4, 5.0
    for k in range(5):
        x0, x1 = (a, b) if k % 2 == 0 else (b, a)
        s = 1 if k % 2 == 0 else -1
        ray(c, [(x0, y), (x1, y - 0.8)], colour="#D97706", width=w)
        y -= 0.8
        ray(c, [(x1, y - 0.02), (x1 + 0.95 * s, y - 0.12)], colour=CRACK, width=max(0.9, w * (1 - KEEP)))
        w = max(0.9, w * KEEP)
    words(c, 6.7, 5.65, "sent out")
    words(c, b + 0.65, 5.1, "taken", colour=CRACK)
    words(c, a - 0.65, 4.4, "taken", colour=CRACK)
    words(c, 6.7, 0.4, "the rays are drawn one under the other so that one can follow them", colour="mutedtext")
