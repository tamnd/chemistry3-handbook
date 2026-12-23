# Citation

Chemotion Repository, Karlsruhe Institute of Technology, <https://www.chemotion-repository.net/>. 13 infrared spectra from 13 records, taken on 23 December 2026. The reference of the book is `chemotionir2026`.

## Files

Each file is in the format JCAMP-DX: some lines about the measurement, then the transmittance at equal steps of the wavenumber. The number in the name is the number of the attachment in the repository.

| File in `extract/` | Substance | Formula | Record | Authors | Bands of the book, per centimetre |
| --- | --- | --- | --- | --- | --- |
| `ketone-on-ring-712450.dx` | 1-(2-fluoro-3-methoxyphenyl)ethanone | C9H9FO2 | <https://doi.org/10.14272/cywineaoqmfobh-uhfffaoysa-n/chmo0000630> | Simone Gräßle, Nicole Jung, Stefan Bräse | 1676 |
| `amino-nitrile-719006.dx` | 2-amino-5-(trifluoromethyl)pyridine-3-carbonitrile | C7H4F3N3 | <https://doi.org/10.14272/zmwlgklnlhlzhy-uhfffaoysa-n/chmo0000630> | Simone Gräßle, Nicole Jung, Stefan Bräse | 3381, 3336, 2232 |
| `phenol-diester-375606.dx` | (3-acetyloxy-5-methylphenyl) ethanoate | C11H12O4 | <https://doi.org/10.14272/kdoycaadbinrep-uhfffaoysa-n/chmo0000630> | Simone Gräßle | 1762 |
| `phenol-diester-2-375947.dx` | the same substance, a second record | C11H12O4 | <https://doi.org/10.14272/kdoycaadbinrep-uhfffaoysa-n/chmo0000630.1> | Simone Gräßle | 1761 |
| `amino-ester-468524.dx` | ethyl 3-amino-4-bromobenzoate | C9H10BrNO2 | <https://doi.org/10.14272/ppvxnrmivxwqkp-uhfffaoysa-n/chmo0000630> | Simone Gräßle | 3471, 3366, 1703 |
| `amino-ester-2-560010.dx` | ethyl 3-amino-4-bromobenzoate | C9H10BrNO2 | <https://doi.org/10.14272/ppvxnrmivxwqkp-uhfffaoysa-n/chmo0000630.1> | Jana Barylko | 3469, 3367, 1704 |
| `diacid-316107.dx` | 2-bromobenzene-1,3-dicarboxylic acid | C8H5BrO4 | <https://doi.org/10.14272/loicbodwtpyjiw-uhfffaoysa-n/chmo0000630> | Janine Haug | 1701, 1677 |
| `dimethyl-ester-313335.dx` | dimethyl 2-bromobenzene-1,3-dicarboxylate | C10H9BrO4 | <https://doi.org/10.14272/ghpomfombisjgm-uhfffaoysa-n/chmo0000630> | Janine Haug | 2953, 1727 |
| `enal-497861.dx` | (E)-3-pyridin-2-ylprop-2-enal | C8H7NO | <https://doi.org/10.14272/zvejscdztxeubm-hwkanzrosa-n/chmo0000630> | Caroline Röttger | 1669, 1628 |
| `keto-ester-575862.dx` | methyl 4-[2-(4-methoxycarbonylphenyl)-2-oxoacetyl]benzoate | C18H14O6 | <https://doi.org/10.14272/pclyikbmkkhymd-uhfffaoysa-n/chmo0000630.2> | Aleksandra Vranic, Stefan Bräse | 1720, 1664 |
| `amide-acid-139847.dx` | (Z)-4-[12-[[(Z)-3-carboxyprop-2-enoyl]amino]dodecylamino]-4-oxobut-2-enoic acid | C20H32N2O6 | <https://doi.org/10.14272/uipwbiziyffhor-xsyhwhkqsa-n/chmo0000630> | Timo Sehn, Hatice Mutlu | 1710, 1634 |
| `alkyne-one-end-584324.dx` | 1-methyl-4-(2-phenylethynyl)benzene | C15H12 | <https://doi.org/10.14272/lenvysamnkkwek-uhfffaoysa-n/chmo0000630> | Aleksandra Vranic, Stefan Bräse | 2208 |
| `alkyne-same-ends-584539.dx` | 1,4-bis[2-(4-methylphenyl)ethynyl]benzene | C24H18 | <https://doi.org/10.14272/xopcwknvznrpkl-uhfffaoysa-n/chmo0000630> | Aleksandra Vranic, Stefan Bräse | none near 2200 |

The bands are those that the authors list in the record. `fetch.py --check` finds these valleys in the curves again.

## Uncertainty

The records give no uncertainty. The instruments are small ones with a diamond on which the sample lies (Bruker Alpha), and the files say that the resolution is 4 per centimetre. Two records of one substance by two people differ by 1 to 3 per centimetre (`amino-ester` and `amino-ester-2`), and two records of another one by 1 (`phenol-diester`). The depth of a band depends on how well the sample lies on the diamond, and light goes deeper into the sample at small wavenumbers. So depths of two files are not compared. The lines beside the bands are not flat in three files (`enal`, `alkyne-one-end`, `alkyne-same-ends`), and there the shape of the bands is distorted.
