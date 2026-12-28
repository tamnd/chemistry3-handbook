"""E3, Chapter 9, fig:nos-five-tastes. Five tastes, what starts each of them and by which way."""

from _e3_09 import (
    FULL,
    GREY,
    INK,
    SUGAR,
    TASTE,
    WATER,
    figure,
    hexagon,
    ion,
    page,
    tint,
    words,
)


@figure("e3-09-five-tastes-five-starters", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table with five rows. Sweet: a sugar, in a pocket, ripe fruit. Umami: a glutamate ion, in a pocket, broth and old "
            "cheese. Bitter: many substances, in a pocket, tonic water. Salty: a sodium ion, through a channel, salted soup. "
            "Sour: a hydrogen ion, through a channel, lemon.")
def five(c):
    page(c, FULL, 2.75)
    for x, t in ((0.4, "the word"), (2.7, "what starts it"), (7.0, "the way"), (10.2, "a food that has it")):
        words(c, x, 6.5, t, "right", "mutedtext")
    c.segment((0.2, 6.15), (13.2, 6.15), color=GREY, width=0.8)
    rows = (("sweet", "a sugar", "in a pocket", "ripe fruit"), ("umami", "a glutamate ion", "in a pocket", "broth, old cheese"), ("bitter", "many substances", "in a pocket", "tonic water"),
            ("salty", "a sodium ion", "through a channel", "salted soup"), ("sour", "a hydrogen ion", "through a channel", "lemon"))
    for k, (name, start, how, food) in enumerate(rows):
        y = 5.55 - 1.15 * k
        color = SUGAR if k < 3 else WATER
        c.rounded_rect(0.2, y - 0.48, 13.2, y + 0.48, 0.1, fill=tint(color, 0.93), color=None)
        words(c, 0.4, y, name, "right", TASTE)
        if name == "sweet":
            hexagon(c, 3.0, y, 0.26)
        elif name == "umami":
            ion(c, 3.0, y, "Glu^-", TASTE, 0.36)
        elif name == "bitter":
            for dx, dy, n in ((-0.22, 0.14, 3), (0.2, 0.16, 5), (0.0, -0.2, 4)):
                c.circle((3.0 + dx, y + dy), 0.16, n=n, fill=tint("#7C3AED", 0.75), color="#7C3AED", width=1.0)
        else:
            ion(c, 3.0, y, "Na^+" if name == "salty" else "H^+", WATER, 0.3)
        words(c, 3.55, y, start, "right", INK)
        words(c, 7.0, y, how, "right", color)
        words(c, 10.2, y, food, "right", INK)
