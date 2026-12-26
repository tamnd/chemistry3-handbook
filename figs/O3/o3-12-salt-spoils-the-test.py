"""O3, Chapter 12: salt spoils the test."""

from _o3_12_draw import FULL, page, ACID, axes, BASE, CENTRE, computed, GREY, lines, model, np, OUT, tint, words, figure


@figure("o3-12-salt-spoils-the-test", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="Three graphs of the rate constant against the acid HA. First, no salt: the line rises although HA does nothing. "
            "Second, with salt: the same reaction gives a flat line. Third, the pH slips from flask to flask: the points go "
            "up on a bent line.")
def salt_spoils_the_test(c):
    page(c, FULL, 3.55)
    q = np.array([0.02, 0.04, 0.06, 0.08])
    rowsy = (("more buffer, more ions", "ions", 1.0 * (1 + 4.0 * q), "ions of the flask", 0.02 * np.arange(1, 5), "it rises, and HA does nothing", OUT),
             ("a salt fills up the ions", "ions", 1.32 + 0 * q, "ions of the flask", 0.02 * np.arange(1, 5), "flat: this is the true answer", CENTRE),
             ("the pH slips", "pH", 10 ** (np.array([0.0, 0.03, 0.05, 0.10])), "", None, "it rises, for there is more H$^+$", BASE))
    for j, (title, kind, y, _, ion, say, ink) in enumerate(rowsy):
        y0 = 6.5 - 2.87 * j
        words(c, 0.25, y0 + 1.95, title, ink, pos="right")
        for i in range(4):
            x = 0.75 + 1.25 * i
            if kind == "ions":
                c.polygon([(x - 0.3, y0), (x + 0.3, y0), (x + 0.3, y0 + 1.5 * ion[i] / 0.08), (x - 0.3, y0 + 1.5 * ion[i] / 0.08)], fill=tint(ACID, 0.45), color=ACID, width=0.8)
                if j == 1 and i < 3:
                    c.polygon([(x - 0.3, y0 + 1.5 * ion[i] / 0.08), (x + 0.3, y0 + 1.5 * ion[i] / 0.08), (x + 0.3, y0 + 1.5), (x - 0.3, y0 + 1.5)], fill="#E5E7EB", color=GREY, width=0.8, dash="dashed")
            else:
                c.rounded_rect(x - 0.5, y0 + 0.5, x + 0.5, y0 + 1.1, 0.08, color=ink, width=0.8, fill="white")
                words(c, x, y0 + 0.8, ("5.00", "4.97", "4.95", "4.90")[i], ink)
        words(c, 2.65, y0 - 0.3, "ions in the four flasks" if kind == "ions" else "pH in the four flasks", "mutedtext")
        at = axes(c, (6.7, 9.5, y0, y0 + 1.75), (0, 0.1), (0.8, 1.6), [0, 0.02, 0.04, 0.06, 0.08], [], "", "", xwords=[""] * 5)
        words(c, 8.1, y0 - 0.3, "[HA]", "mutedtext")
        words(c, 6.45, y0 + 0.9, "$k_\\mathrm{obs}$", pos="left")
        c.path([at(0, 1.0 if j != 1 else 1.32)] + [at(u, v) for u, v in zip(q, y)], color=ink, width=1.2, dash="dashed")
        for u, v in zip(q, y):
            computed(c, *at(u, v), ink, 0.09)
        lines(c, 9.9, y0 + 0.95, {0: ["it rises, and HA", "does nothing"], 1: ["flat: this is", "the true answer"], 2: ["it rises, for there", "is more H$^+$"]}[j], ink, pos="right")
    model(c, 13.4, 8.6)
