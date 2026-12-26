# Citation

Albert Einstein, "Die Plancksche Theorie der Strahlung und die Theorie der spezifischen Wärme", *Annalen der Physik* **327** (fourth series, volume 22), 180-190 (1907). doi:[10.1002/andp.19063270110](https://doi.org/10.1002/andp.19063270110). We read the scan of the volume at the Internet Archive.

The book reference is `einstein1907` in `refs/einstein1907.yaml`.

## Who measured

The heats are measurements of H. F. Weber on diamond. The author of the paper took them from the tables of Landolt and Börnstein. We did not see the paper of Weber, and not those tables.

## What it holds

`extract/table-page-190.csv` is the table of page 190, all twelve lines: the temperature in K, the heat capacity of one mole of carbon atoms in cal/(mol K), and the number x that the author computed for each line. In his letters x = TL/(βλ), which is the temperature divided by that of the step. He used λ = 11.0 µm and β = 4.86 × 10⁻¹¹.

## A printing error in the paper

The last column has 9,6638 at 879.7 K. All other lines are the temperature divided by 1325 K, and this gives 0,6638. The file keeps the printed number. In the text layer of the scan other digits are wrong. The image is right, and we typed from the image.

## Two typings

The table was typed two times from the image, first line by line and then column by column. The same program typed both. No person has compared them with the paper. `fetch.py --check` compares the two.

## Uncertainty

- The paper gives no uncertainty for the heats, and it does not say how they were measured.
- The unit of the paper is the calorie. The books of this series use 4.184 J for it. With the constant 5.94 of the author for 3R in cal/(mol K) the hot limit would be 24.85 J/(K mol) and not 24.94.
- The best curve of one step misses the twelve heats by 0.5 J/(K mol) in the mean.
