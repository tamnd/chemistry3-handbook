# Citation

The 32 crystal classes, counted by a program of Chemistry 3.0. No table was copied and nothing was downloaded. Everybody can make the same file with `fetch.py`. Cite the set as "crystal classes, Chemistry 3.0, data set crystal-classes".

A list to compare with stands at <https://en.wikipedia.org/wiki/Crystallographic_point_group>, opened on 24 December 2026. A program compared the 32 rows: name, crystal name and number of moves are the same in all of them.

## File

`extract/classes.csv` has 32 rows.

| Column | What it holds |
| --- | --- |
| `class` | the name of the class as for molecules, after Schoenflies |
| `crystal_name` | the short name that is used for crystals; `-3` stands for a 3 with a bar |
| `moves` | how many moves the class has, with the one that does nothing |
| `centre` | `yes` if the inversion is one of them |
| `only_turns` | `yes` if there is no mirror and no other improper move |
| `direction` | `yes` if there is an arrow that all moves leave as it is |
| `push_numbers` | how many numbers one must measure to know the voltage for each push |
| `voltage` | `yes` if this number is not zero |

## How it was made

The program begins with two groups: the 48 moves of a cube and the 24 moves of a prism with six sides. A crystal has only axes of the orders 1, 2, 3, 4 and 6, and each class fits into one of the two groups. The program finds all groups inside them. Two groups are of one kind if they have the same numbers of moves of each kind, and 32 kinds are left.

For the column `direction` it takes the mean of the traces of all moves. For the column `push_numbers` it takes the mean of the products of two traces: that of the arrow, and that of the push, which changes like the products of two coordinates.

## Uncertainty

- Nothing here is measured. All numbers are whole numbers, and the program stops if one is not.
- The names were typed by us, each with moves that make the group. The program stops if a name has no kind or a kind has no name. It does not notice if two names are exchanged. The comparison with the list was made for this, and it found no exchange.
- The table says which classes *allow* a voltage. It says nothing about its size.
