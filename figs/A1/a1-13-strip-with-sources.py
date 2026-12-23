"""A1, Chapter 13, fig:ubg-strip-sources. One doubt under each of the seven verbs, and its number if it has one."""

from _a1 import VERBS
from _a1_13 import SMALL, STRUT, WRONG, W, page, strip
from chb.figlib import FULL, figure

H = 2.1
DOUBT = {"ask": ("another", "box"), "sample": ("tablets", "differ"), "prepare": ("the flask,", "a loss"), "separate": ("what else", "takes iodine"),
         "measure": ("another eye,", "another blue"), "compare": ("the salt,", "the time"), "tell": ("rounding", "too early")}
NUMBER = {"ask": "?", "sample": "0.40", "prepare": "0.10", "separate": "?", "measure": "0.60", "compare": "0.30", "tell": "0"}


@figure("a1-13-strip-with-sources", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The strip of the seven verbs. Under each stands a doubt and its number in percent: another box, no number; tablets differ, 0.40; the flask and a loss, 0.10; what else takes iodine, "
            "no number; another eye, 0.60; the salt and the time, 0.30; rounding, 0.")
def walk(c):
    page(c, FULL, H)
    at = strip(c, 0.1, W - 0.35, 4.6, lit=[v for v in VERBS if NUMBER[v] != "?"], h=0.8)
    for v in VERBS:
        x = at[v] - 0.1
        c.arrow((x, 4.1), (x, 3.55), color="muted", width=0.8)
        for k, t in enumerate(DOUBT[v]):
            c.text((x, 3.2 - 0.42 * k), STRUT + t, size=SMALL)
        none = NUMBER[v] == "?"
        c.rounded_rect(x - 0.6, 1.35, x + 0.6, 1.95, 0.08, fill="white", color=WRONG if none else "muted", width=1.2 if none else 0.8, dash="dashed" if none else "solid")
        c.text((x, 1.65), STRUT + NUMBER[v], color=WRONG if none else "ink")
    c.text((W / 2, 0.7), STRUT + "in the fields: one standard uncertainty in percent, or no number yet", color="mutedtext", size=SMALL)
