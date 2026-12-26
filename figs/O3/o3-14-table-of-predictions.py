"""O3, Chapter 14: table of predictions."""

from _o3_14_draw import FULL, page, A, B, grid, figure


@figure("o3-14-table-of-predictions", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table with five tests as rows: the rate of the exo ester, one hand at the start, a spectrum in the greatest "
            "cold, one heavy hydrogen atom, and the distances. The columns say what model A foretells, what model B "
            "foretells, and what would rule one of them out.")
def table_of_predictions(c):
    page(c, FULL, 2.9)
    grid(c, 0.1, 7.25, (2.65, 3.2, 3.2, 4.2), [
        ["test", "model A, two forms", "model B, one form", "what would rule one out"],
        [["rate of the", r"\textit{exo} ester"], ["like that of", "a similar molecule"], ["higher"], ["nothing: a rate looks at", "the pass"]],
        [["one hand", "at the start"], ["no hand, if the", "forms change fast"], ["no hand, always"], ["a hand that is left:", "rules out B"]],
        [["the greatest", "cold"], ["two sets of lines", "at some point"], ["one set of lines"], ["two sets: rules out B"]],
        [["one heavy", "hydrogen"], ["a large gap"], ["a small gap"], ["a small gap: rules out A,", "a large one: B"]],
        [["distances"], ["C6 close to one"], ["C6 equally far", "from both"], ["either result"]],
    ], 1.28, 0.7, inks={1: A, 2: B})
