"""T4, Chapter 10, fig:ole-bag-pipe-film. Four things on one scale of density, and the share of crystal computed from it."""

from _t4_10 import FULL, GOOD, GREY, METAL, NEW, SHARE, dot, figure, page, says, tint, words

H = 3.3
ROWS = [("bag", "thin soft bag", "LDPE", NEW), ("pallet", "film round a pallet", "LLDPE", METAL), ("gas", "gas pipe", "between", "#8F5B00"), ("water", "water pipe, milk bottle", "HDPE", GOOD)]


def thing(c, what, x, y, ink):
    if what == "bag":
        c.polygon([(x - 0.32, y - 0.4), (x + 0.32, y - 0.4), (x + 0.4, y + 0.2), (x - 0.4, y + 0.2)], fill=tint(ink, 0.7), color="ink", width=1.0)
        for s in (-1, 1):
            c.path([(x + s * 0.3, y + 0.2), (x + s * 0.28, y + 0.45), (x + s * 0.1, y + 0.45), (x + s * 0.08, y + 0.2)], color="ink", width=1.0)
    elif what == "pallet":
        for k in range(2):
            for j in range(2):
                c.polygon([(x - 0.4 + 0.4 * k, y - 0.2 + 0.32 * j), (x + 0.4 * k, y - 0.2 + 0.32 * j), (x + 0.4 * k, y + 0.12 + 0.32 * j), (x - 0.4 + 0.4 * k, y + 0.12 + 0.32 * j)], fill=tint(ink, 0.7), color="ink", width=0.8)
        c.segment((x - 0.46, y - 0.24), (x + 0.46, y - 0.24), color="ink", width=1.6)
        for s in (-0.38, 0, 0.38):
            c.segment((x + s, y - 0.24), (x + s, y - 0.4), color="ink", width=1.6)
    else:
        r = 0.2 if what == "gas" else 0.28
        c.polygon([(x - 0.35, y - r), (x + 0.3, y - r), (x + 0.3, y + r), (x - 0.35, y + r)], fill=tint(ink, 0.7), color="ink", width=1.0)
        c.circle((x + 0.3, y), r, n=40, fill="#ffffff", color="ink", width=1.0)


@figure("t4-10-bag-pipe-film", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four rows. A thin soft bag of LDPE has a density of 0.920 and 49 percent crystal, a film round a pallet of LLDPE 0.918 and 47 percent, a gas pipe 0.935 "
            "and 59 percent, a water pipe of HDPE 0.955 and 72 percent.")
def views(c):
    page(c, FULL, H)
    d = lambda v: 5.3 + (v - 0.91) / 0.05 * 4.0                                              # noqa: E731
    b = lambda v: 10.0 + v / 100 * 2.6                                                       # noqa: E731
    words(c, d(0.935), 7.85, r"density in $\mathrm{g/cm^3}$")
    words(c, b(50), 7.85, "share of crystal")
    for v in (0.91, 0.92, 0.93, 0.94, 0.95, 0.96):
        c.segment((d(v), 1.35), (d(v), 7.35), color="#D4D4D8", width=0.6, layer=1)
        words(c, d(v), 1.0, f"{v:.2f}")
    for k, (what, name, kind, ink) in enumerate(ROWS):
        y = 6.6 - 1.45 * k
        dens, share = SHARE[kind]
        thing(c, what, 0.75, y, ink)
        lines = ["water pipe,", "milk bottle"] if "," in name else [name]
        words(c, 1.45, y + 0.2 + 0.2 * (len(lines) - 1), lines, pos="right")
        words(c, 1.45, y - 0.25 - 0.2 * (len(lines) - 1), kind if kind != "between" else "in between", pos="right", colour=ink)
        c.segment((d(0.91), y), (d(0.96), y), color=GREY, width=0.8)
        dot(c, d(dens), y, colour=ink, r=3.2)
        words(c, d(dens), y + 0.42, f"{dens:.3f}", colour=ink)
        c.polygon([(b(0), y - 0.25), (b(100), y - 0.25), (b(100), y + 0.25), (b(0), y + 0.25)], color=GREY, width=0.8)
        c.polygon([(b(0), y - 0.25), (b(share), y - 0.25), (b(share), y + 0.25), (b(0), y + 0.25)], fill=tint(ink, 0.55), color=ink, width=0.8)
        words(c, b(100) + 0.1, y, rf"{share}\%", pos="right", colour=ink)
    says(c, 13.2, 0.35, "computed from one density chosen inside each range")
