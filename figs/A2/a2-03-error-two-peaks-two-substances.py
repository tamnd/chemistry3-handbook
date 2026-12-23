"""A2, Chapter 3, fig:twp-error. The wrong idea of two substances beside one pure substance with atoms of two weights."""

from _a2_03 import FULL, GREY, STRUT, balls, cross, figure, hook, page, small


@figure("a2-03-error-two-peaks-two-substances", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Left: two bottles of different colour are poured together into one spectrum, with a cross beside it. Right: one "
            "bottle with molecules of one kind, half of them with a dark ring. Below both stand the same two bars.")
def error_two_peaks_two_substances(c):
    page(c, FULL, 2.95)
    for x0, title in ((0.1, "two substances?"), (6.95, "one substance, two weights")):
        c.rounded_rect(x0, 0.15, x0 + 6.4, 7.3, 0.15, color=GREY, width=0.8, fill="white")
        c.text((x0 + 3.2, 6.9), STRUT + title)
        small(c, (x0 + 1.5, x0 + 4.9, 0.55, 2.25), (100, 97), room=1.6, width=9)
        c.arrow((x0 + 3.2, 3.15), (x0 + 3.2, 2.5), color="ink", width=1.4)
    for x, fill, w in ((1.75, "#93C5FD", "a"), (4.85, "#FDE68A", "b")):
        c.rounded_rect(x - 1.05, 3.35, x + 1.05, 5.75, 0.25, color="ink", width=1.1, fill="white")
        c.rounded_rect(x - 0.3, 5.75, x + 0.3, 6.35, 0.05, color="ink", width=1.0, fill="#94A3B8")
        for k in range(6):
            u, v = x - 0.62 + 0.62 * (k % 3), 3.95 + 1.05 * (k // 3)
            if w == "a":
                c.circle((u, v), 0.21, color="ink", fill=fill, width=0.8)
            else:
                c.polygon([(u - 0.22, v - 0.2), (u + 0.22, v - 0.2), (u, v + 0.24)], color="ink", width=0.8, fill=fill)
    cross(c, 5.95, 0.75, 0.2)
    x = 10.15
    c.rounded_rect(x - 2.1, 3.35, x + 2.1, 5.75, 0.25, color="ink", width=1.1, fill="white")
    c.rounded_rect(x - 0.35, 5.75, x + 0.35, 6.35, 0.05, color="ink", width=1.0, fill="#94A3B8")
    for k in range(8):
        balls(c, "bromomethane", x - 1.47 + 0.98 * (k % 4), 4.0 + 1.08 * (k // 4), 0.18, tilt=20, heavy=k in (1, 2, 4, 7))
    hook(c, 12.8, 0.8, 0.22)
