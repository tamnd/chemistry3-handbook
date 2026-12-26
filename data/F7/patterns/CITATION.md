# Citation

The 17 plane groups, worked out by a program of Chemistry 3.0. No table was copied and nothing was downloaded. Everybody can make the same files with `fetch.py`. Cite the set as "plane groups, Chemistry 3.0, data set patterns".

A list of the names to compare with stands at <https://en.wikipedia.org/wiki/Wallpaper_group>, opened on 24 December 2026. An older list with the short names is in the paper of Bodner on the Alhambra (2013).

## Files

`extract/moves.csv` has one line for each move in one cell. A point with the parts x and y goes to a x + b y + u and c x + d y + v. The parts are counted in steps of the cell.

`extract/groups.csv` has 17 rows.

| Column | What it holds |
| --- | --- |
| `name` | the name in the full form of the International Tables |
| `old_name` | the short form that many books use |
| `lattice` | the kind of plane lattice |
| `largest_turn` | the largest order of a turn that fits |
| `moves` | how many moves there are for one point of the lattice |
| `mirror` | `yes` if a mirror line fits |
| `mirror_ways` | in how many directions the mirror lines run |
| `centres_on_mirrors` | `yes` if each centre of the largest turn lies on a mirror line |
| `glide` | `yes` if there is a line on which only a glide fits, and no mirror |

## How it was made

For each group the program begins with one to three moves and multiplies them until nothing new comes. It then looks for the lines and the centres of all moves in the cell and answers the questions of the key in Chapter 13 of Volume F7. The arithmetic uses fractions, so there is no rounding.

## Uncertainty

- Nothing here is measured. The program stops if a move changes a distance, if two names have the same answers, or if the key leads to a wrong name.
- The names were typed by us, each with the moves that make the group. The program does not notice if two names are exchanged together with their place in the key. An agent compared the answers with what the page above says of each of the 17 groups: turns, mirrors, their directions, and glides. They agree. No person compared them.
- The program does not show that there are no more than 17 groups.
