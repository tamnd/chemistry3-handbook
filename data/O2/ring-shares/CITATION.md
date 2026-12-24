# Citation

Roger Taylor, "Substitution Reactions in Aromatic Systems", *Chimia* 22 (1968), number 1, pages 1 to 8, https://www.chimia.ch/chimia/article/download/1968_1/7716/26088. The book reference is `taylor1968`. The review collects measurements of its author and of others. We read pages 3, 4, 5 and 7 on 2026-12-24 and not the first papers.

## Files

- `extract/factors.csv`: partial rate factors for the exchange of a heavy hydrogen atom of the ring against a light one, from Tables 7, 8 and 9 and formula 20. One place of benzene has the factor 1.
- `extract/ortho-to-para.csv`: Table 11 of page 5, half of the *ortho* product divided by the *para* product, for reactions that are more and more choosy. One row of the page has no factor for toluene, and its cell is empty here. The third column of rings (biphenyl) and the column of the acids are not copied.
- `extract/charges.csv`: formula 13 of page 5, the positive charge at three places of the ion, from the shifts of an ion with five methyl groups on its ring in the nuclear magnetic resonance.
- `extract/speeds-and-shares.csv`: ours. The speed of a ring is the sum of its factors divided by 6, and a share is the factor times the number of its places, divided by the sum. `fetch.py --check` works them out again.

| Column | What it holds |
| --- | --- |
| `page`, `table`, `formula` | the place in the review |
| `ring`, `place` | names of today; the review writes OMe, Me and Cl |
| `places_in_ring` | how many places of this kind the ring has; not in the review, it follows from the shape |
| `factor` | the speed of one place, with one place of benzene as 1, at 70 °C |
| `para_factor_of_toluene` | the factor of the *para* place of toluene in the same reaction, a measure of how choosy it is |

## Two typings

`extract/` was typed ring by ring and `typed-again/` place by place, on another look at the page images. The two are the same in each cell. One program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the paper, so that a person can do it.

## Uncertainty

- The review gives no errors. The *meta* factor of chlorobenzene has one digit, so it can be off by half of its value.
- The temperature of 70 °C stands beside the factor 450 of toluene in Table 11, and in the text on page 7 for another ring of the same work. Tables 8 and 9 do not repeat it.
- The factors belong to one reaction, the exchange of hydrogen. For another newcomer the numbers are different. The order of the rings stays the same in most cases, and the factors do not.
