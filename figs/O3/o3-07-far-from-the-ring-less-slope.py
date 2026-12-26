"""O3, Chapter 7, fig:ham-far-less. The lines of the benzoic acids and of the phenylacetic acids, drawn from their slopes."""

import numpy as np
from _o3_07 import CENTRE, FULL, OUT, RHO, SIGMA_NAME, figure, graph, line, page, ring, say


@figure("o3-07-far-from-the-ring-less-slope", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two lines through zero in a graph against sigma. The benzoic acids have the slope 1.00, the phenylacetic acids 0.49. Beside "
            "each line stands its acid: in the first one the acid group sits on the ring, in the second one a CH2 group stands between.")
def far_less(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.3, 1.1, 7.6, 5.75), (-0.4, 0.9), (-0.5, 1), SIGMA_NAME, r"$\lg(K/K_0)$", [-0.4, 0, 0.4, 0.8], [-0.5, 0, 0.5, 1])
    for slope, colour, words in ((RHO["benzoic acids in water"], CENTRE, "1.00"), (RHO["phenylacetic acids"], OUT, "0.49")):
        line(c, f, slope, 0, -0.38, 0.88, colour, 1.8)
        say(c, *(np.array(f(0.9, slope * 0.88)) + (0.1, 0)), words, colour, "right")
    ring(c, "acid", 9.3, 4.75, para="G", bond=0.6, colours={7: CENTRE})
    ring(c, "far acid", 9.3, 2.15, para="G", bond=0.6, colours={12: OUT}, letters=(12,))
    say(c, 8.9, 6.1, "a benzoic acid", CENTRE, "right")
    say(c, 8.9, 0.55, "a phenylacetic acid", OUT, "right")
