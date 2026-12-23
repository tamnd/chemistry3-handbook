# Citation

Stanislao Cannizzaro, *Sketch of a Course of Chemical Philosophy*, Alembic Club Reprints, Number 18, Edinburgh 1911, page 9. The letter was first printed in Italian in *Il Nuovo Cimento*, volume 7 (1858), pages 321 to 366.

The book reference is `cannizzaro1858` in `refs/cannizzaro1858.yaml`. The page was read as a picture on the Internet Archive: page 9 is leaf 17 of <https://archive.org/details/sketchofcourseof00cannrich>.

## What the table holds

Cannizzaro compares gases and vapours in equal volumes. The weight of half a molecule of hydrogen is his unit, 1. So a molecule of hydrogen weighs 2, and the weight of any other molecule is two times its density against hydrogen. His table gives the weight of each molecule and the weights of the elements in it.

This is a data set to analyse. Do not make these gases: many of them are toxic, and some burn.

## Files

| File | What it holds |
| --- | --- |
| `extract/page-9.csv` | The 34 rows as they are printed. `name`: the name on the page. `today`: the name of today. `molecule`: the weight of the molecule. Then the weight of each element in it. Hydrogen comes first here, and on the page it often stands last |
| `extract/lab.csv` | The thirteen gases of the data lab, taken out of `page-9.csv` by `fetch.py`. `density_to_hydrogen` is computed: half of `molecule` |

The names of today are ours. So is the order of the columns.

## Two typings

The table was typed two times, and a program compared the two. The first typing was made by a program that read the picture of the page. The second was made from the machine text that the Internet Archive gives with the scan. In that text 19 marks were misread, such as `i 24` for 124 and `JOG` for 200, and they were settled with the picture. After this the 94 numbers of the two typings are the same. No person has compared the table with the book yet.

Each row was also checked by its sum: the weights of the elements give the weight of the molecule in all 34 rows.

## Uncertainty

- Cannizzaro gives no error. In a note on page 7 he says that his densities are approximate, and that he comes closer when he brings them into harmony with the chemical data. So the numbers of page 9 are not raw measured values.
- The numbers are rounded to whole numbers and halves.
- Phosphorus has 32 on the page. The value of today is 30.97. The page does not say how he came to 32.
- The row of sulphur over 1000 °C has a question mark on the page.
