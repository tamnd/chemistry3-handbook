# Citation

No source: we counted. `fetch.py` makes each count of this folder from the shape and from the list of the ligands. Nobody typed a number, and anybody can run the program again: <https://github.com/tamnd/chemistry3-handbook/blob/main/data/I2/isomer-counts/fetch.py>.

## What is counted

- Five shapes: a regular octahedron, a prism of three sides with all edges equal, a flat regular hexagon, a square and a regular tetrahedron. The metal is in the middle.
- The letters A to F are different ligands that hold with one atom. AA is a ligand that holds with two atoms, and the two places must be neighbours: the ends of an edge.
- Two arrangements are one form when a turn puts one on the other. The last column counts a form and its mirror image as one, too.

## Files

| File | What it holds |
| --- | --- |
| `extract/counts.csv` | for each complex and shape: all arrangements, the turns of the shape, the arrangements that a turn leaves unchanged (added over all turns), the forms, and the forms when mirror images are one |
| `extract/forms.csv` | each form with one arrangement of it. The places are in the order of `SHAPES` in `fetch.py`: for the octahedron 1 is the top, 2 to 5 go round the belt, and 6 is the bottom. The letters x, y, z show the two places of one ligand AA |

## Uncertainty

- The counts are exact for the five ideal shapes. The program makes each one in two ways: by heaps of equal arrangements, and by the mean number of arrangements that a turn leaves unchanged.
- A count says how many forms a shape allows. It does not say that all of them can be made, and it does not say how long one lasts.
- A ring that bends to one side can add more forms. The count takes each ligand AA as a straight edge.
