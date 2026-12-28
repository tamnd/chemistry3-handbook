"""M3, Chapter 1, Section 2. Five parts and the four lines of their jobs."""

# names
from _m3 import COMPOSITE, page, rect, says, words
from _m3_01 import table

from chb.figlib import BACK, FULL, figure, tint
# end

H = 2.75
ROWS = ((r"\textbf{front glass}", ["show the picture"], ["harder than a key:", "more than 4.5"], ["thin"], ["glass, 5.5"]),
        (r"\textbf{frame}", ["hold all parts"], ["does not stay bent", "under a person"], ["light"], ["aluminium alloy"]),
        (r"\textbf{magnet}", ["strong field beside", "a coil"], ["fits in the speaker,", "stays a magnet"], ["strong"], ["rare earths"]),
        (r"\textbf{capacitor}", ["hold charge near", "a chip"], ["bears the voltage"], ["small"], ["tantalum"]),
        (r"\textbf{weight}", ["shake the phone"], ["fits in a corner"], ["heavy"], ["tungsten"]))


@figure("m3-01-job-in-four-lines", size=(FULL, H), kind="drawing", aspect="auto",
        alt="A table of five parts, front glass, frame, magnet, capacitor and weight of the motor, with function, limit, aim and the material that was chosen.")
def draw(c):
    page(c, FULL, H)
    xs = [0.25, 2.65, 6.0, 9.35, 10.75, 13.35]
    ys = [6.15, 5.12, 4.09, 3.06, 2.03, 1.0]
    rect(c, 10.67, 0.95, 13.35, 6.75, colour=None, width=0, fill=tint(COMPOSITE, 0.92), layer=BACK)
    for x, w in zip(xs, ("part", "function", "limit", "aim", "chosen")):
        words(c, x + 0.08, 6.45, w, pos="right", gap=0, colour="mutedtext")
    table(c, xs, ys, ROWS)
    says(c, 13.35, 0.45, "our words; the last three materials after the U.S. Geological Survey")
