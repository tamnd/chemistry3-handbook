"""M1, Chapter 13, fig:hrd-four-behaviours. Four places of the room between the two temperatures, and what the chains do there."""

import math

from _m1_13 import COLD, CRYSTAL, HOT, LOOSE, ROOM, Net, Scale, dot, page, panel, plate, tangle, tint, words

from chb.figlib import FULL, figure


@figure("m1-13-four-behaviours", size=(FULL, 3.0), kind="phase-map",
        alt="Four panels. In each one a small scale of temperatures with the room, the glass transition and the melting stands above a drawing. 1: room below the transition, still chains, stiff. 2: room "
            "between the two, plates and moving chains, tough. 3: room above the transition and no crystals, a net with ties, rubber. 4: room above both, free chains with long arrows, a thick liquid.")
def four(c):
    page(c, FULL, 3.0)
    places = (("1", "stiff", 0.18, 0.5, 0.85), ("2", "tough", 0.5, 0.2, 0.82), ("3", "soft, or a rubber", 0.72, 0.3, None), ("4", "thick liquid", 0.85, 0.2, 0.55))
    for k, (n, t, room, glass, melt) in enumerate(places):
        x = 0.1 + 3.36 * k
        panel(c, x, 0.95, x + 3.2, 4.75, k=0.97)
        words(c, x + 1.6, 0.5, f"{n}: {t}")
        s = Scale(x + 0.15, x + 3.05, 0, 1)
        y = 5.7
        c.arrow((s(0), y), (s(1.02), y), color="ink", width=0.8)
        if melt:
            c.segment((s(glass), y), (s(melt), y), color=tint(CRYSTAL, 0.5), width=4.0)
            dot(c, (s(melt), y), "circle", HOT, r=0.12)
            words(c, s(melt), y + 0.45, r"$T_\mathrm{m}$", HOT)
        dot(c, (s(glass), y), "open", COLD, r=0.12)
        words(c, s(glass), y + 0.45, r"$T_\mathrm{g}$", COLD)
        c.segment((s(room), y - 0.28), (s(room), y + 0.28), color=ROOM, width=2.2)
        words(c, s(room), y - 0.55, "room", ROOM)
        a = [(0.5, 1.5, 30), (2.5, 1.7, 120), (0.6, 4.2, -40), (2.6, 4.1, 200)]
        if k == 0:
            tangle(c, (x + 0.15, 1.1, x + 3.05, 4.6), 7, 48, seed=14)
        elif k == 1:
            plate(c, x + 0.55, 2.3, 1.1, 0.19, 5)
            plate(c, x + 1.95, 2.3, 1.1, 0.19, 5)
            tangle(c, (x + 0.15, 1.1, x + 3.05, 2.1), 4, 34, seed=15)
            tangle(c, (x + 0.15, 3.6, x + 3.05, 4.6), 4, 34, seed=16)
        elif k == 2:
            Net(4, 4, 0.78, seed=5, slack=2.2, reach=1.3).draw(c, (x + 0.42, 1.65), 1.0, colour=LOOSE)
        else:
            tangle(c, (x + 0.15, 1.1, x + 3.05, 4.6), 6, 38, seed=18)
        if k:
            for p, q, w in a:
                r = 0.62 if k == 3 else 0.36
                u, v = math.cos(math.radians(w)), math.sin(math.radians(w))
                c.arrow((x + p, q), (x + p + r * u, q + r * v), color=HOT, width=1.6)
