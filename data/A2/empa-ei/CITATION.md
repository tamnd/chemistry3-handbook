# Citation

Empa, Laboratory for Air Pollution and Environmental Technology, 28 records of the folder `Empa_Air_Pollution` in MassBank, with dates from November 2025 to October 2026. The state is commit `a35b0885ace0b48a497650695c31893d10a3b032` of <https://github.com/MassBank/MassBank-data>, taken on 23 December 2026. The reference of the book is `empaei2025`.

## Files

The names of the files in `extract/` begin with `MSBNK-Empa_Air_Pollution-EAP__`, and this is also the accession number of the record.

| End of the name | Substance | Formula | Peaks | Date of the record |
| --- | --- | --- | --- | --- |
| `1_1_DICHLOROETHENE` | 1,1-Dichloroethene | C2H2Cl2 | 36 | 2026-10-08 |
| `1_2_DICHLOROETHENEE` | 1,2-dichloroethene, E | C2H2Cl2 | 30 | 2026-07-02 |
| `1_2_DICHLOROETHENEZ` | 1,2-dichloroethene(Z) | C2H2Cl2 | 29 | 2026-07-02 |
| `2_METHYLBUTANE` | 2-methylbutane, i-pentane | C5H12 | 38 | 2025-11-25 |
| `ACETALDEHYDE` | acetaldehyde | C2H4O | 29 | 2025-11-25 |
| `BENZENE` | benzene | C6H6 | 62 | 2026-10-26 |
| `BROMOETHANE` | Bromoethane | C2H5Br | 31 | 2026-10-08 |
| `CBRCLCF2` | 1-Bromo-1-chloro-2,2-difluoroethene | C2BrClF2 | 69 | 2026-10-08 |
| `CCL4` | Carbon tetrachloride | CCl4 | 19 | 2025-11-25 |
| `CFC_12` | Dichlorodifluoromethane | CCl2F2 | 34 | 2025-11-25 |
| `CH2BR2` | Dibromomethane | CH2Br2 | 8 | 2025-11-25 |
| `CH2CL2` | Dichloromethane | CH2Cl2 | 23 | 2025-11-25 |
| `CH3BR` | Bromomethane | CH3Br | 10 | 2025-11-25 |
| `CH3CL` | Chloromethane | CH3Cl | 12 | 2025-11-25 |
| `CH3I` | methyl iodide | CH3I | 6 | 2026-10-22 |
| `CHCL3` | chloroform | CHCl3 | 18 | 2025-11-25 |
| `CHLOROBENZENE` | chlorobenzene | C6H5Cl | 43 | 2025-11-25 |
| `CHLOROETHANE` | chloroethane | C2H5Cl | 28 | 2026-02-19 |
| `COS` | carbonyl sulfide | COS | 13 | 2025-12-10 |
| `DECANE` | Decane | C10H22 | 23 | 2026-10-08 |
| `ETHANE` | ethane | C2H6 | 6 | 2025-12-18 |
| `FLUOROBENZENE` | fluorobenzene | C6H5F | 64 | 2026-02-19 |
| `H_1202` | Dibromodifluoromethane | CBr2F2 | 71 | 2026-02-16 |
| `H_1211` | Bromochlorodifluoromethane | CBrClF2 | 25 | 2025-11-25 |
| `N_HEPTANE` | heptane | C7H16 | 51 | 2025-11-25 |
| `N_HEXANE` | Hexane | C6H14 | 36 | 2025-11-25 |
| `PROPANE` | propane | C3H8 | 17 | 2025-11-25 |
| `TOLUENE` | methylbenzene | C7H8 | 52 | 2025-11-25 |

In each file `PK$PEAK` has one row for a peak: the $m/z$, the intensity in the units of the instrument, and the height with 999 for the tallest peak. `PK$ANNOTATION` has formulas that the authors propose, with an error computed as formula less measured. The books compute measured less formula, so the sign is the other way round.

## Uncertainty

The records give no uncertainty. The line `RESOLUTION 3000` is the only word on the instrument's quality. Our own comparison with exact masses gives errors from about -40 to +40 ppm, and they are larger at small masses than near 80 u. The peaks of one record are mostly wrong in the same direction. A height of 0 means less than one thousandth of the tallest peak. Some small peaks have no formula in the record, and the record does not say why. Not all peaks need to come from the named gas.
