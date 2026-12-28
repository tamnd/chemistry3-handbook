"""Q2, Chapter 5, fig:sad-opening. A tube with ammonia gas, molecules that turn inside out, and a wave of 23.87 GHz that goes through it."""
from _q2_05 import BACK, FULL, STRUT, figure, lines, math, np, page, tint, umbrella

WAVE_COLOR = "#EA580C"


@figure("q2-05-opening-clock-of-ammonia", size=(FULL, 2.6), kind="drawing",
        alt="A long closed glass tube that lies across the page. In it float seven ammonia molecules, each a blue ball with three small white balls. Some have the blue ball above the white ones and some below, and a double arrow beside each one shows that it turns inside out. An orange wave enters the tube from a horn at the left and leaves it at the right.")
def drawing(c):
    page(c, FULL, 2.6)
    # the horn at the left, the receiver at the right
    c.polygon([(0.25, 2.95), (0.8, 2.95), (1.55, 2.2), (1.55, 4.9), (0.8, 4.15), (0.25, 4.15)], color="#475569", fill="#CBD5E1", width=1.2)
    c.polygon([(13.15, 2.95), (12.6, 2.95), (11.85, 2.2), (11.85, 4.9), (12.6, 4.15), (13.15, 4.15)], color="#475569", fill="#CBD5E1", width=1.2)
    c.rounded_rect(2.0, 1.45, 11.4, 5.65, 0.55, color="#64748B", fill=tint("#38BDF8", 0.93), width=2.2, layer=BACK)
    x = np.linspace(1.6, 11.8, 400)
    c.path(list(zip(x, 3.55 + 0.62 * np.sin(2 * math.pi * (x - 1.6) / 1.7))), color=tint(WAVE_COLOR, 0.35), width=2.4, layer=BACK)
    for x, y, h, turn in ((3.0, 4.45, 38, 8), (4.35, 2.45, -38, -14), (5.75, 4.5, -38, 12), (6.75, 2.5, 38, 0), (8.0, 4.4, 38, -18), (9.05, 2.5, -38, 14), (10.1, 4.45, -38, -6)):
        umbrella(c, (x, y), h=h, scale=0.0078, turn=turn, rn=0.25, rh=0.18)
        c.arrow((x + 1.13, y - 0.05), (x + 1.13, y + 0.5), color="ink", width=1.0)
        c.arrow((x + 1.13, y + 0.05), (x + 1.13, y - 0.5), color="ink", width=1.0)
    lines(c, 0.9, 6.15, "a radio", "wave", color="muted")
    c.text((6.7, 6.1), STRUT + "ammonia gas in a tube", color="muted", gap=0)
    lines(c, 12.5, 6.15, "what comes", "through", color="muted")
    lines(c, 6.7, 0.95, "Each molecule turns inside out about 24 thousand million times in a second.", color="muted")
