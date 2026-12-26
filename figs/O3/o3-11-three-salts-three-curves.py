"""O3, Chapter 11, fig:ipr-three-salts-three-curves. Three effects of a salt on the rate, computed from an invented set of constants."""

from _o3_11 import INKS, common, graph, model, page, plain, trap, words
from chb.figlib import FULL, figure


@figure("o3-11-three-salts-three-curves", size=(FULL, 2.55), kind="graph",
        alt="Three curves that start at 1 without salt. The salt Z rises gently in a straight line to 1.3. The common ion falls to 0.4. The trap rises steeply to nearly 2 and then goes on gently.")
def views(c):
    page(c, FULL, 2.55)
    f = graph(c, (1.6, 1.35, 9.9, 5.35), (0, 0.05), (0, 2.6), "salt, mol/L", "rate, divided by the rate without salt", (0, 0.01, 0.02, 0.03, 0.04, 0.05), (0, 1, 2), ["0", "0.01", "0.02", "0.03", "0.04", "0.05"])
    for law, ink, dash, t in ((trap, INKS[0], "solid", "a trap for pairs"), (plain, INKS[1], "dashed", "the salt Z"), (common, INKS[3], "dash dot", "the common ion")):
        f.curve(law, 0, 0.05, color=ink, width=1.6, dash=dash, n=400)
        words(c, 10.15, f(0, law(0.05))[1], t, ink)
    model(c, 13.3, 0.25)
