# Citation

Three papers from the series *Det Kgl. Danske Videnskabernes Selskab, Mathematisk-fysiske Meddelelser*, open at https://gymarkiv.sdu.dk/MFM/kdvs/ and read on 2026-12-24:

- J. Bjerrum, "Untersuchungen über Kupferammoniakverbindungen I", 11, no. 5, 1931. The book reference is `bjerrum1931`.
- J. Bjerrum, the same, II, 11, no. 10, 1932: `bjerrum1932`.
- J. Bjerrum, P. Andersen, "Metal Ammine Formation in Aqueous Solution V", 22, no. 7, 1945: `bjerrum1945`.

## Files

- `extract/glasses.csv`: table 3 of 1931. Thirteen solutions of copper(II) with ammonia at 18 °C, with 2 mol/L of an ammonium salt in the water.
- `extract/steps.csv`: the logarithm of the constant of each step: nickel(II), cobalt(II) and zinc(II) with ammonia and five metals with ethane-1,2-diamine (en) from tables 2 and 1 of 1945; copper(II) with ammonia from 1931, and its fifth step from 1932. The paper prints the constants of copper themselves, and we took the logarithm.
- `extract/light.csv`: seven of the twelve mixtures of table 24 of 1932. How much light copper(II) takes at nine wavelengths, in L/(mol cm).
- `extract/single-ions.csv`: table 26 of 1932. The same for copper(II) with 0 to 5 ammonia.
- `extract/zinc-en.csv`: the first fifteen lines of table 6 of 1945. Zinc(II) with en at 25 °C, measured with a glass electrode.

| Column | What it holds |
| --- | --- |
| `copper_total`, `ammonia_total`, `zinc_total`, `en_total` | what was put in, in mol/L |
| `ammonia_free` | ammonia that no metal holds, in mol/L. In 1931 it was measured. For the mixtures of 1932 the paper computed it from the constants |
| `held_for_each_copper`, `held_for_each_zinc` | the mean ligand number |
| `en_not_held_by_zinc` | en with and without protons, in mol/L |
| `minus_log_free_en` | minus the logarithm of the free en, in mol/L |
| `nm700` to `nm520` | the wavelength in nm |
| `salt_in_the_water` | the salt that all solutions of this row have |

An empty cell means that the paper has no number there, or that we did not type it. `held_for_each_copper` is a column of the paper too. The lab of the chapter lets a reader compute it, and this column is there to compare with.

## How the numbers were checked

The numbers were typed from images of the pages. A program then looked for each of them in the text layer of the same papers, and found all of them. The text layer was made by a machine for the archive, so it is a second reading, but not one by a person. No person has compared the tables with the pages yet.

`fetch.py --check` does what a reader can do with paper. It computes the mean ligand number from the totals and from the constants, and it mixes the spectra of the single ions by their shares. All thirteen glasses, all fifteen lines of zinc and all seven mixtures fit.

## Uncertainty

- The constants of copper with ammonia are for 18 °C and those of the other metals for 30 °C (zinc with en: 25 °C). Do not subtract one from another.
- All constants with ammonia are for 2 mol/L of an ammonium salt, those with en for 1 mol/L of a potassium salt. They are not for an ionic strength of 0.
- In glass 13 the constants give 3.95 and the paper has 3.93. A fifth ammonia begins to come there.
