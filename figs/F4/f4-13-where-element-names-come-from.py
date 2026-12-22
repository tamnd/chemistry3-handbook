"""F4, Chapter 13, fig:wor-origins. The 118 names by their origin, after wikipediaelementnames2026. The sorting is ours."""

from _f4_world import HUE, ORIGIN, pale

from chb.figlib import FULL, figure
from chb.figlib.ptable import ptable, square

WORDS = {"place": "a place", "person": "a person", "god or sky": "a god, a hero, the sky", "property": "a property",
         "old word": "a mineral, another substance, an old word"}
SHADE = {"place": 0.72, "person": 0.72, "god or sky": 0.72, "property": 0.72, "old word": 0.86}


@figure("f4-13-where-element-names-come-from", size=(FULL, 3.0), kind="periodic-table",
        alt="The periodic table in five colours by the origin of the name: 28 places, 16 persons, 16 gods, heroes or things in the sky, "
            "31 properties, and 27 names from a mineral, another substance or an old word. The persons stand mostly in the last row.")
def where_element_names_come_from(c):
    ptable(c, colours={s: pale(HUE[k], SHADE[k]) for k, group in ORIGIN.items() for s in group})
    for i, (k, words) in enumerate(WORDS.items()):
        x, y = ((2.9, -0.35 - 1.0 * i) if i < 3 else (8.8, -0.35 - 1.0 * (i - 3)))
        square(c, x, y, pale(HUE[k], SHADE[k]), 0.3)
        if i == 4:
            c.text((x + 0.5, y), f"{len(ORIGIN[k])}: a mineral, another", pos="right", gap=0)
            c.text((x + 0.5, y - 0.75), "substance, an old word", pos="right", gap=0)
        else:
            c.text((x + 0.5, y), f"{len(ORIGIN[k])}: {words}", pos="right", gap=0)
