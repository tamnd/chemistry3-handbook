# Citation

The twenty forms of a molecule AX₅ with five numbered atoms, and the thirty steps between them, worked out by a program of Chemistry 3.0. No table was copied and nothing was downloaded. Everybody can make the same files with `fetch.py`. Cite the set as "map of Berry steps, Chemistry 3.0, data set berry-map".

The numbers to compare with, twenty arrangements that can all be reached, stand at <https://en.wikipedia.org/wiki/Berry_mechanism>, opened on 24 December 2026. The way of the atoms was proposed by R. S. Berry in 1960 (10.1063/1.1730820). We have read only the title of his paper.

## Files

`extract/forms.csv` has 20 rows.

| Column | What it holds |
| --- | --- |
| `form` | the name: the two atoms on the axis, the smaller number first, and a sign. With + the other three rise against the clock when you look from the smaller number of the axis, with - they rise with the clock |
| `axis` | the two atoms on the axis |
| `ring_from_the_first_against_the_clock` | the other three, seen from the smaller number of the axis |
| `even` | `yes` if an even number of exchanges of two atoms leads back to the order 1, 2, 3, 4, 5 |
| `steps_from_12+` | the smallest number of steps from the form 12+ |

`extract/steps.csv` has 30 rows: a form, the atom that stays in its place, and the form after the step. Each step can be taken in both directions, and it stands here once.

## How it was made

The program lists all 120 orders of five numbers on the five places and puts two orders together if one of the six turns of the shape carries one into the other. That gives twenty. For the steps it moves the five directions as Berry described it, with one bond at rest, and reads the new form from the angles.

## Uncertainty

- Nothing here is measured. The program stops if a count is wrong, if a step cannot be undone, or if the shape halfway is not a pyramid with four equal bonds round the fifth one.
- The map says which forms are neighbours. It does not say how often a real molecule takes a step, and it does not exclude other ways than this one.
- The names with + and - are ours.
