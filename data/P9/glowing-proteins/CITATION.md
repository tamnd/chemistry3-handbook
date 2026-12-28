# Citation

- Three proteins: FPbase, the open data base of fluorescent proteins, the entries EGFP (R9NL8), mTurquoise2 (7AV5G) and mVenus (WCSN6), https://www.fpbase.org, read through its interface for programs on 2026-12-28. The book references are `fpbaseegfp2026`, `fpbasemturquoise2026` and `fpbasemvenus2026`.
- Quinine in dilute sulfuric acid: a report of the National Bureau of Standards on a standard, the book reference is `velapoldi1980`. The yield is for sulfuric acid of 0.5 mol/L. The lifetime, 19.2 ± 0.1 ns, stands in Table 4 for sulfuric acid of 0.05 mol/L and in the certificate at the end for 0.5 mol/L. Table 11 has 0.55 and 20.2 ns for one acid with 1 mol/L of H⁺. Read again on 2026-12-28.
- The complex of ruthenium: the Wikipedia page "Tris(bipyridine)ruthenium(II) chloride", the book reference is `wikipediarubpy2026`.

## What it is

For each of five substances the wavelength that it takes best, the wavelength at which it glows most, the molar absorption coefficient, the quantum yield and the lifetime. `fetch.py` computes from the last two how quickly each one shines and how quickly it loses energy without light.

## Files

| File | What it holds |
| --- | --- |
| `extract/five.csv` | the table by rows, with the book reference of each row |

`fetch.py` holds the same numbers a second time, typed by columns, with other units for the yield and the lifetime, and compares the two. Both typings are by one program, so this check is weaker than two separate readers. No person has compared them with the sources yet.

## Uncertainty

- The sources give no uncertainty for the proteins. A yield of 0.93 has two digits, so the dark share 0.07 is known to a seventh at the best.
- FPbase names one paper for each protein. We have not opened these papers, and the entries do not say with which light the yields were measured.
- The yield of the ruthenium complex belongs to water with air in it. The page does not say this for the lifetime.
