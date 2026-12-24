# Citation

Fifteen character tables, found by a program of Chemistry 3.0. No table was copied and nothing was downloaded. Everybody can make the same file with `fetch.py`.

A list to compare with stands at <https://en.wikipedia.org/wiki/List_of_character_tables_for_chemically_important_3D_point_groups>, opened on 24 December 2026. A program compared all fifteen tables with it: the names of the rows, the sizes of the classes and the 666 numbers are the same.

## File

`extract/tables.csv` has one line for each number of each table, 666 in all.

| Column | What it holds |
| --- | --- |
| `group` | the name of the group, after Schoenflies, without a small line |
| `moves` | how many moves the group has |
| `row` | the name of the row; `'` and `"` are one prime and two |
| `class` | the name of the class; `s` stands for a mirror |
| `class_size` | how many moves the class has |
| `character` | the sum of the diagonal |

## How it was made

The program has the moves of each group as matrices for x, y and z. It finds the classes from them. Then it looks for all rows of +1 and −1 that multiply as the moves do, takes the sums for x, y and z, multiplies rows by rows, and takes away what is known, until there are as many rows as classes. It stops if two rows do not stand at a right angle, if the squares of the first column do not add up to the number of moves, or if a row differs from the table that the figures of the volume use.

## Uncertainty

- Nothing here is measured. All numbers are whole numbers, and the program stops if one is not.
- The names of the rows and classes were typed by us. The numbers do not depend on them.
- The names depend on the choice of the axes. Other books can exchange the numbers 1 and 2 in the names of some rows.
- No group with a row that needs complex numbers is among the fifteen.
