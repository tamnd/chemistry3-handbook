"""O3, Chapter 8, fig:kie-three-views. What you see, what the particles have, what you write."""

from _o3_08 import FILL, FULL, GREY, HEAVY, IN, LIGHT, OUT, figure, frame, page, say, tint
@figure("o3-08-three-views-isotope", size=(FULL, 2.25), aspect="auto", kind="three-views",
        alt="Three frames. What you see: two flasks with the same clear liquid. The particles: a hydrogen atom with one proton, and a deuterium "
            "atom with one proton and one neutron, in electron clouds of the same size. What you write: k H, k D, and k H over k D = 6.7.")
def three_views(c):
    page(c, FULL, 2.25)
    for k, t in enumerate(("what you see", "the particles", "what you write")):
        x = 0.1 + 4.45 * k
        frame(c, x, 0.2, x + 4.25, 5.0)
        say(c, x + 2.12, 5.35, t)
    for x, t in ((1.25, "H"), (3.2, "D")):
        c.polygon([(x - 0.72, 1.4), (x + 0.72, 1.4), (x + 0.42, 2.5), (x - 0.42, 2.5)], fill=tint(IN, 0.82), color=None, layer=FILL)
        c.path([(x - 0.2, 4.1), (x - 0.2, 3.3), (x - 0.72, 1.4), (x + 0.72, 1.4), (x + 0.2, 3.3), (x + 0.2, 4.1)], color="ink", width=1.0)
        say(c, x, 0.85, "with " + t, "mutedtext")
    for x, heavy in ((5.65, False), (7.7, True)):
        c.circle((x, 2.9), 0.92, fill=tint(GREY, 0.86), color=GREY, width=0.7, layer=FILL)
        ink = HEAVY if heavy else LIGHT
        c.circle((x - (0.2 if heavy else 0), 2.9), 0.22, fill=tint(OUT, 0.55), color=OUT, width=1.0)
        c.text((x - (0.2 if heavy else 0), 2.9), "$+$")
        if heavy:
            c.circle((x + 0.24, 2.9), 0.22, fill=tint(GREY, 0.5), color="ink", width=1.0)
            say(c, x, 1.45, "D", ink)
        else:
            say(c, x, 1.45, "H", ink)
    say(c, 6.67, 0.75, "D has one neutron more", "mutedtext")
    c.text((11.1, 3.9), "$k_\\mathrm{H}$", color=LIGHT)
    c.text((11.1, 3.1), "$k_\\mathrm{D}$", color=HEAVY)
    c.text((11.1, 1.7), "$\\dfrac{k_\\mathrm{H}}{k_\\mathrm{D}} = 6.7$")
