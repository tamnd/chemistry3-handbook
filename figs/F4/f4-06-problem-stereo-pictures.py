"""F4, Chapter 6, fig:dep-problem-models. Five clay models for a problem: draw each with wedges."""

from _f4_06 import FIVE_MODELS, balls, model_places, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-06-problem-stereo-pictures", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five clay models with a grey ball in the middle. A: black at the upper left and blue at the upper right in the page, "
            "white in front, red behind. B: red at the lower left and black at the lower right, blue in front, white behind. "
            "C: white below left and red above left, black in front, blue behind. D: black above right and blue below right, red "
            "in front, white behind. E: white at the upper left, red at the upper right, blue in front, black behind.")
def problem_stereo_pictures(c):
    page(c, FULL, 1.75, low=0.0)
    for k, model in enumerate(FIVE_MODELS):
        x, side = 1.35 + 2.69 * k, model[0] in (0, 180)
        balls(c, (x, 2.45), model_places(*model), scale=0.95, r=0.36, core=0.3, turn=0 if side else 24, tilt=24 if side else 0,
              names=False)
        c.text((x, 0.4), "ABCDE"[k])
