# Citation

US Environmental Protection Agency, *Method 200.7: Trace elements in water, solids, and biosolids by inductively coupled plasma-atomic emission spectrometry*, revision 5.0, January 2001, Table 1 on page 51 and Table 2 on page 53, <https://www.epa.gov/sites/default/files/2015-08/documents/method_200-7_rev_5_2001.pdf>. Each page has the word "Draft". Read on 2026-12-24.

The guide values are from the page "Secondary Drinking Water Standards: Guidance for Nuisance Chemicals" of the same authority, read on 2026-12-24. The column `comes_from` is from the Atomic Spectra Database of NIST, read on 2026-12-24.

The references of the book are `epametals2001`, `epasecondary2026` and `kramida2024` in `refs/`.

## What the numbers are

The limit is three times the scatter of a blank in one instrument, in micrograms in a litre. The method calls the limits estimates and a guide. The neighbours are the elements that disturbed the line at 100 milligrams in a litre in an instrument with a window of 0.035 nm. The worst one stands first. `none` is the word None of the method. The method has 31 rows. This folder has the eight that Chapter 6 of A3 uses.

## Uncertainty

The document gives no uncertainty for the limits. It says that they are estimates and that the limits of the method depend on the sample. Use them to compare the size of two limits, and do not read a small difference as a real one. No person has compared our rows with the document.

## Files

| File | What it holds |
| --- | --- |
| `extract/lines.csv` | Eight metals: the line in nm, atom or ion, the limit, the guide value where the page has one, and the neighbours |
| `typed-again/lines.csv` | The same rows, typed a second time by the same AI agent. No person has compared them with the document |
