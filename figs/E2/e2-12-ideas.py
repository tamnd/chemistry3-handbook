"""E2, Chapter 12: three pictures of ideas. Three things to do, three meanings of clean, and the way from a place to a choice."""

from _e2_12 import (
    BLUE,
    CLAY,
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    IRON,
    LIFE,
    SAND,
    STUFF,
    WATER,
    arrow,
    card,
    dots,
    figure,
    house,
    np,
    page,
    plume,
    room,
    spread,
    tint,
    well,
    words,
)


def ground(c, x0, x1, y0, y1, color=SAND):
    """A piece of ground with grass on it."""
    room(c, x0, y0, x1, y1, tint(color, 0.35), None)
    c.segment((x0, y1), (x1, y1), color=LIFE, width=1.8)


@figure("e2-12-three-things-to-do", size=(FULL, 3.1), kind="drawing",
        alt="Three cards. Take it away: a hole, and a lorry with the red load; digger, pump; and where is it now? Change it: red dots go into a grey wall and grey rings come out; iron, microbes; and what has it become? Stop its road: a red patch in the ground under a cover, with walls at both sides; cover, tight wall, a rule; and who looks after it?")
def three(c):
    page(c, FULL, 3.1)
    for k, (name, how, ask) in enumerate((("take it away", "digger, pump", "Where is it now?"), ("change it", "iron, microbes", "What has it become?"), ("stop its road", "cover, tight wall, rule", "Who looks after it?"))):
        x0 = 0.15 + 4.45 * k
        x1 = x0 + 4.25
        m = (x0 + x1) / 2
        card(c, x0, 0.2, x1, 7.6, (STUFF, COMPUTED, IRON)[k])
        words(c, m, 7.1, rf"\textbf{{{name}}}", (STUFF, COMPUTED, IRON)[k])
        ground(c, x0 + 0.25, x1 - 0.25, 2.6, 4.6)
        if k == 0:
            c.polygon([(x0 + 0.6, 4.65), (x0 + 1.9, 4.65), (x0 + 1.65, 3.3), (x0 + 0.85, 3.3)], fill="white", color=None)
            c.path([(x0 + 0.6, 4.6), (x0 + 0.85, 3.3), (x0 + 1.65, 3.3), (x0 + 1.9, 4.6)], color=INK, width=1.1)
            c.polygon([(x0 + 2.25, 5.0), (x0 + 3.35, 5.0), (x0 + 3.35, 5.45), (x0 + 2.25, 5.45)], fill="#CBD5E1", color=INK, width=0.9)
            c.polygon([(x0 + 2.3, 5.45), (x0 + 3.3, 5.45), (x0 + 3.05, 5.95), (x0 + 2.55, 5.95)], fill=tint(STUFF, 0.25), color=STUFF, width=0.9)
            c.polygon([(x0 + 3.4, 5.0), (x0 + 3.85, 5.0), (x0 + 3.85, 5.5), (x0 + 3.7, 5.8), (x0 + 3.4, 5.8)], fill="#94A3B8", color=INK, width=0.9)
            for x in (2.55, 3.05, 3.6):
                c.circle((x0 + x, 4.87), 0.2, color=INK, fill="white", width=1.6)
            arrow(c, (x0 + 1.25, 4.0), (x0 + 2.2, 5.6), GREY, 1.4)
        elif k == 1:
            room(c, x0 + 0.25, 2.6, x1 - 0.25, 4.2, tint(BLUE, 0.55), None)
            room(c, m - 0.3, 2.6, m + 0.3, 4.6, "#94A3B8", INK)
            dots(c, [(x0 + 0.6, 3.7), (x0 + 0.95, 3.1), (x0 + 1.3, 3.6)], r=3.0)
            dots(c, [(x1 - 0.6, 3.7), (x1 - 0.95, 3.1), (x1 - 1.3, 3.6)], r=3.0, color=GREY, hollow=True)
            arrow(c, (x0 + 0.7, 5.2), (x1 - 0.7, 5.2), COMPUTED, 1.6)
        else:
            c.polygon([(m - 0.75, 4.35), (m + 0.75, 4.35), (m + 0.55, 3.2), (m - 0.55, 3.2)], fill=tint(STUFF, 0.25), color=STUFF, width=0.9)
            c.segment((m - 1.0, 2.75), (m - 1.0, 4.6), color=CLAY, width=5.0)
            c.segment((m + 1.0, 2.75), (m + 1.0, 4.6), color=CLAY, width=5.0)
            c.segment((m - 1.15, 4.72), (m + 1.15, 4.72), color="#111827", width=4.0)
            house(c, x1 - 0.55, 4.62, 0.42, 0.32, chimney=False)
        words(c, m, 2.0, how, size=FINE)
        words(c, m, 1.05, rf"\textit{{{ask}}}", (STUFF, COMPUTED, IRON)[k])


@figure("e2-12-three-meanings-of-clean", size=(FULL, 2.9), kind="drawing",
        alt="Three pieces of the same ground with a house. As before: no red dot. Below the limit: three red dots, and a dashed line named limit above a small bar. No road to people: many red dots under a black cover, and the well of the house is crossed out.")
def clean(c):
    page(c, FULL, 2.9)
    for k, (name, one, two) in enumerate((("as before", "nothing is left", "that was not there"), ("below the limit", "a little is left,", "less than a rule allows"), ("no road to people", "much may be left,", "and nobody meets it"))):
        x0 = 0.2 + 4.45 * k
        x1 = x0 + 4.1
        m = (x0 + x1) / 2
        words(c, m, 6.95, rf"\textbf{{{name}}}", COMPUTED)
        ground(c, x0, x1, 1.7, 4.6)
        room(c, x0, 1.7, x1, 3.3, tint(BLUE, 0.55), None)
        house(c, x1 - 0.75, 4.6, 0.8, 0.6)
        well(c, x1 - 1.65, 4.6, 2.2, s=0.8)
        n = (0, 3, 24)[k]
        if n:
            dots(c, spread(24, x0 + 0.3, 1.95, x0 + 2.0, 4.1, seed=6, far=0.3)[:n], r=2.8)
        if k == 1:
            c.segment((x0 + 0.35, 5.95), (x0 + 1.75, 5.95), color=INK, width=1.0, dash="dashed")
            words(c, x0 + 1.05, 6.25, "limit", size=FINE)
            c.segment((x0 + 0.35, 5.0), (x0 + 1.75, 5.0), color=INK, width=0.9)
            c.polygon([(x0 + 0.85, 5.0), (x0 + 1.25, 5.0), (x0 + 1.25, 5.5), (x0 + 0.85, 5.5)], fill=tint(STUFF, 0.25), color=STUFF, width=0.9)
        if k == 2:
            c.segment((x0 + 0.1, 4.7), (x0 + 2.15, 4.7), color="#111827", width=4.0)
            for s in (-1, 1):
                c.segment((x1 - 1.65 - 0.35, 4.85 - 0.35 * s), (x1 - 1.65 + 0.35, 4.85 + 0.35 * s), color=STUFF, width=2.4)
        words(c, m, 1.15, one, size=FINE)
        words(c, m, 0.6, two, size=FINE)


@figure("e2-12-summary-repair", size=(FULL, 3.1), kind="drawing",
        alt="Four steps from left to right. What and where: a plume with a source, a tongue and a well. How fast: a long blue arrow for the water and a shorter red one for the substance. Choose: take it away, change it, stop its road. Say which clean: as before, below the limit, no road. A curved arrow named measure again goes from the last step back to the first.")
def summary(c):
    page(c, FULL, 3.1)
    heads = ("what and where?", "how fast?", "choose", "which clean?")
    inks = (STUFF, WATER, IRON, COMPUTED)
    for k in range(4):
        x0 = 0.15 + 3.35 * k
        x1, m = x0 + 3.0, x0 + 1.5
        card(c, x0, 1.8, x1, 7.4, inks[k])
        words(c, m, 6.85, rf"\textbf{{{heads[k]}}}", inks[k])
        if k < 3:
            arrow(c, (x1 + 0.04, 4.6), (x1 + 0.33, 4.6), INK, 1.4)
        if k == 0:
            ground(c, x0 + 0.2, x1 - 0.2, 3.4, 5.4)
            plume(c, x0 + 0.65, 4.1, 1.6, 0.6)
            c.polygon([(x0 + 0.4, 5.35), (x0 + 0.9, 5.35), (x0 + 0.8, 4.0), (x0 + 0.5, 4.0)], fill=tint(STUFF, 0.2), color=STUFF, width=0.8)
            well(c, x1 - 0.55, 5.4, 1.6, s=0.7)
            words(c, m, 2.9, "source, plume, well", size=FINE)
        elif k == 1:
            arrow(c, (x0 + 0.3, 5.5), (x0 + 0.3 + 2.4, 5.5), WATER, 3.0)
            arrow(c, (x0 + 0.3, 4.5), (x0 + 0.3 + 2.4 / 1.62, 4.5), STUFF, 3.0)
            words(c, x0 + 0.3, 5.95, "water", WATER, pos="right", size=FINE)
            words(c, x0 + 0.3, 4.05, "substance", STUFF, pos="right", size=FINE)
            words(c, m, 2.9, r"divide by $R_\mathrm{f}$", size=FINE)
        elif k == 2:
            for y, t in ((5.7, "take it away"), (4.6, "change it"), (3.5, "stop its road")):
                c.rounded_rect(x0 + 0.2, y - 0.38, x1 - 0.2, y + 0.38, 0.12, color=IRON, width=0.9, fill="white")
                words(c, m, y, t, size=FINE)
        else:
            for y, t in ((5.7, "as before"), (4.6, "below the limit"), (3.5, "no road to people")):
                c.rounded_rect(x0 + 0.2, y - 0.38, x1 - 0.2, y + 0.38, 0.12, color=COMPUTED, width=0.9, fill="white")
                words(c, m, y, t, size=FINE)
    a, b = 0.15 + 1.5, 0.15 + 3.35 * 3 + 1.5
    t = np.linspace(0, 1, 40)
    way = [(b + (a - b) * v, 1.65 - 4 * 0.9 * v * (1 - v)) for v in t]
    c.path(way[:-2], color=GREY, width=1.4)
    arrow(c, way[-3], way[-1], GREY, 1.4)
    words(c, (a + b) / 2, 1.2, "measure again", GREY)
