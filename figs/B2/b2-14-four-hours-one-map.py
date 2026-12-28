"""B2, Chapter 14, four hours one map."""

from _b2_14 import MEAL, MISSING, MORNING, RUN, mini, page, panel, words

from chb.figlib import FULL, figure

H = 3.6


@figure("b2-14-four-hours-one-map", size=(FULL, H), kind="map",
        alt="Four panels with the same small map of nine stations. After a meal glucose goes to glycogen and to the fire, and fatty acids go to fat. On a run glycogen and fat go to the fire and lactate appears. In the morning glycogen and pyruvate give glucose, and fat burns. Without insulin the same as in the morning, and glucose, fatty acids and ketone bodies are red.")
def f(c):
    page(c, FULL, H)
    for k, (head, on, up, ink) in enumerate((("after a meal", MEAL, (), "#15803D"), ("on a run", RUN, (), "#BE123C"), ("in the morning", MORNING, (), "#1D4ED8"),
                                             ("without insulin", MISSING, ("glucose", "fatty", "ketone"), "#1F2937"))):
        x, y = 0.1 + 6.7 * (k % 2), 4.68 - 4.58 * (k // 2)
        panel(c, x, y, x + 6.56, y + 4.4, ink, k=0.96)
        words(c, x + 3.28, y + 4.05, head, ink)
        mini(c, x + 0.98, y + 0.45, 4.45, 2.95, on, up=up)
