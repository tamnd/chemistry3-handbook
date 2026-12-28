# Citation

- **The waves, the strengths and the shapes** are from the Computational Chemistry Comparison and Benchmark Database (CCCBDB), NIST Standard Reference Database 101, Release 22, May 2022, editor Russell D. Johnson III, <https://cccbdb.nist.gov/>. We asked the pages "vibrational frequencies" and "geometry" for eleven molecules on 28 December 2026. Others computed these numbers, and *nothing here is measured.*

## What it holds

| File | What it holds |
| --- | --- |
| `extract/waves.csv` | method, molecule or shape, waves in 1/cm with no factor, infrared strengths in km/mol, and the number of motions that share the wave |
| `extract/places.csv` | the places of the atoms of dimethyl ether and of two shapes of ethanol, in pm |

The set is 6-31G* everywhere. The names of the source are "HF", "B3LYP" and "PBEPBE". We write PBE for the last one.

## What is missing

The page of the gauche shape of ethanol has a list for HF/6-31G*, and none for B3LYP/6-31G* or PBE/6-31G*. So the folder has none.

## Uncertainty

- In ethane six of the waves belong to two motions each. The source lists such a pair once, and it does not say if the strength counts one motion or both. We copied the strength as it stands.
- The waves are harmonic and rounded to one wave per centimetre. Each molecule stands at the structure that its own level found.
- `fetch.py --check` counts the lists and the waves, looks for imaginary ones, and compares the sums of the methods. It also lays the list of formaldehyde with B3LYP beside our own run in `data/Q2/spectra-5`. The two differ by 2.3 waves per centimetre at most.
