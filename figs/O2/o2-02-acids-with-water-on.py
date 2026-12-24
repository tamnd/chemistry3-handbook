"""O2, Chapter 2, fig:add-acids-with-water. Pyruvic acid and the pyruvate ion with their hydrates, and the shares at 25 °C."""

from _o2_02 import CENTRE, FULL, K, both, ce, figure, page, say, share, sk

H = 2.75


@figure("o2-02-acids-with-water-on", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two lines. First: pyruvic acid plus water in balance with its hydrate, constant 1.4, and a bar that is full for 58 percent. Second: the pyruvate "
            "ion plus water in balance with its hydrate, constant 0.06, and a bar that is full for 5.7 percent. In each hydrate the carbon atom beside the acid "
            "group has two OH groups.")
def acids(c):
    page(c, FULL, H)
    for name, form, wet, y in (("pyruvic acid", "2-oxopropanoic-acid", "pyruvic-acid-hydrate", 5.3), ("pyruvate ion", "pyruvate", "pyruvate-hydrate", 1.95)):
        s = share(K[name])
        d = sk(c, form, 1.6, y)
        c.circle(tuple(d.atom(2)), 0.2, color=CENTRE, width=1.2, fill=None)
        c.text((3.25, y), "$+$")
        c.text((4.05, y), ce("H2O"))
        both(c, (4.8, y), 1.1, back=1.1)
        d = sk(c, wet, 7.3, y)
        c.circle(tuple(d.atom(2)), 0.2, color=CENTRE, width=1.2, fill=None)
        c.text((10.75, y + 1.0), r"$K_\mathrm{h} = " + f"{K[name]:g}$")
        c.rounded_rect(9.0, y - 0.05, 12.5, y + 0.4, 0.04, color="ink", width=0.8, fill="white")
        c.polygon([(9.0, y - 0.05), (9.0 + 3.5 * s, y - 0.05), (9.0 + 3.5 * s, y + 0.4), (9.0, y + 0.4)], fill=CENTRE, color=None)
        say(c, 10.75, y - 0.45, f"{100 * s:.2g} \\% are the hydrate")
        say(c, 0.2, y + 1.45, name if name.endswith("acid") else "the pyruvate ion", pos="right")
    c.segment((0.1, 3.7), (13.35, 3.7), color="light", width=0.8)
