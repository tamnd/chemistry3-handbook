# Citation

The forms of bullvalene with ten numbered CH groups, sorted by the number of steps from one of them, counted by a program of Chemistry 3.0. No table was copied and nothing was downloaded. Everybody can make the same file with `fetch.py`. Cite the set as "forms of bullvalene, Chemistry 3.0, data set bullvalene-map".

The number to compare with, 10!/3 = 1,209,600, stands at <https://en.wikipedia.org/wiki/Bullvalene>, opened on 24 December 2026.

## Files

`extract/forms-by-steps.csv` has two columns: `steps`, and `forms`, the number of forms that you reach in so many steps and not in fewer.

## How it was made

The program writes the ten numbers on the ten places of the molecule. In one step a bond of the ring of three opens, a new bond closes between two arms, and two double bonds move. Each form has three such steps. The program begins with one form and takes all steps until nothing new comes. Orders that a turn about the axis carries into each other are one form.

## Uncertainty

- Nothing here is measured. The program stops if a step opens or closes more than one bond, or if the number of all forms is not 10!/3.
- Form and mirror image count as two. The coordinates in the program are rough and serve only to tell the hand.
- The count says which forms can be reached. It does not say how long this takes.
