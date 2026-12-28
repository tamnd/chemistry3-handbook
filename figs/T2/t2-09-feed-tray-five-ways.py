"""T2, Chapter 9, fig:dst-feed-tray-five-ways. One mole of feed in five states: what goes down as liquid and what goes up as vapour."""

from _t2_09 import FEED, FULL, GREY, HEAT, LIQUID, STATES, VAPOUR, flux, page, tray, words

from chb.figlib import figure

WIDE = 4.0                                                          # points of the arrow for one mole


@figure("t2-09-feed-tray-five-ways", size=(FULL, 3.0), kind="drawing",
        alt="Five trays side by side. Cold liquid sends 1.2 moles down and takes 0.2 out of the vapour. Boiling liquid sends 1 down. "
            "Half vapour sends 0.5 down and 0.5 up. Vapour sends 1 up. Hot vapour sends 1.2 up and takes 0.2 out of the liquid.")
def views(c):
    page(c, FULL, 3.0)
    for i, (q, name) in enumerate(STATES):
        x = 1.05 + 2.55 * i
        a, b = x - 0.85, x + 1.0
        for s in (a, b):
            c.segment((s, 2.35), (s, 5.6), color="ink", width=1.4)
        tray(c, a + 0.03, b - 0.03, 3.85, 0.0, right=True, chan=0.5, lip=0.2, drop=False)
        words(c, x + 0.05, 7.05, name)
        c.arrow((a - 0.38, 4.75), (a + 0.45, 4.75), color=FEED, width=2.2)
        down, up = q, 1 - q
        m = b - 0.27
        if down > 0:
            c.arrow((m, 3.9), (m, 2.5), color=LIQUID, width=WIDE * down)
        elif down < 0:
            c.arrow((m, 2.5), (m, 3.6), color=LIQUID, width=WIDE * -down, dash="dashed")
        if up > 0:
            c.arrow((x + 0.12, 4.15), (x + 0.12, 5.55), color=VAPOUR, width=WIDE * up)
        elif up < 0:
            c.arrow((x + 0.12, 5.55), (x + 0.12, 4.45), color=VAPOUR, width=WIDE * -up, dash="dashed")
        say = lambda v: f"{v:+.1f}".replace("-", "−").replace("+0.0", "0")                       # noqa: E731
        words(c, x + 0.07, 6.1, say(up), colour=VAPOUR if up else GREY)
        words(c, m - 0.05, 1.95, say(down), colour=LIQUID if down else GREY)
        words(c, x + 0.05, 1.2, f"$q = {q:g}$")
    words(c, 0.2, 0.45, "The numbers are moles for each mole of feed: blue is added to the vapour, ochre to the liquid.", pos="right", colour="mutedtext")
