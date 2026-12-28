"""B2, Chapter 14, stores in megajoules."""

from _b2_14 import FAT_INK, STORES, SWEET, page, tint, words

from chb.figlib import FULL, figure

H = 2.2


@figure("b2-14-stores-in-megajoules", size=(FULL, H), kind="graph",
        alt="Four lines of bars. Glucose in the blood 0.07 MJ, no bar to be seen. Glycogen 8.8 MJ, a short bar. Protein 170 MJ, pale and hatched. Fat 444 MJ, the longest bar.")
def f(c):
    page(c, FULL, H)
    for k, (name, t, ink) in enumerate((("glucose", "glucose in the blood", SWEET), ("glycogen", "glycogen", "#F59E0B"), ("protein", "protein, no store", "#94A3B8"), ("fat", "fat", FAT_INK))):
        y, v = 4.85 - 1.2 * k, STORES[name]
        words(c, 3.7, y, t, pos="left")
        w = v / 444 * 7.6
        if w > 0.05:
            c.polygon([(3.95, y - 0.32), (3.95 + w, y - 0.32), (3.95 + w, y + 0.32), (3.95, y + 0.32)], fill=tint(ink, 0.6 if name == "protein" else 0.1), color=ink, width=0.9,
                      **({"dash": "dashed"} if name == "protein" else {}))
        words(c, 4.1 + w, y, {"glucose": "0.07 MJ", "glycogen": "8.8 MJ", "protein": "170 MJ", "fat": "444 MJ"}[name], pos="right")
    c.segment((3.95, 0.7), (3.95, 5.35), color="ink", width=1.2)
