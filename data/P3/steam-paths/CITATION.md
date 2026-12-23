# Citation

National Institute of Standards and Technology, *NIST Chemistry WebBook*, Standard Reference Database 69, "Thermophysical Properties of Fluid Systems", water, <https://webbook.nist.gov/chemistry/fluid/>, read on 2026-12-23. The book reference is `nistfluid2026` in `refs/`.

These are not readings. The page computes them from an equation for the properties of water that was fitted to the measurements of many laboratories.

## Files

Each row has the volume in L/mol, the energy and the enthalpy in kJ/mol, and the entropy in J/(mol K), with the decimals of the page.

| File | What it holds |
| --- | --- |
| `extract/isobar-1bar.csv` | steam at 1 bar from 140 to 200 °C in steps of 5 |
| `extract/isobar-2bar.csv` | steam at 2 bar from 140 to 200 °C in steps of 5 |
| `extract/isotherm-140C.csv` | steam at 140 °C from 1 to 2 bar in steps of 0.1 |
| `extract/isotherm-200C.csv` | steam at 200 °C from 1 to 2 bar in steps of 0.1 |

## Uncertainty

- The page gives no error for a single number.
- The last decimal is rounded: 0.0005 L/mol, 0.5 J/mol and 0.005 J/(mol K). A difference of two energies can be wrong by 1 J/mol from the rounding.
- The entropy of the page and the sums of heat over temperature come from the same equation. That they agree is a test of the sums, and not of the second law.
- The zero of the energy and of the entropy is the one of the page. Only differences have a meaning here.
