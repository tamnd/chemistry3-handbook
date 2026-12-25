# Citation

*Microwave Spectral Tables, Triatomic Molecules*, National Institute of Standards and Technology, the table of carbonyl sulfide, <https://physics.nist.gov/PhysRefData/MolSpec/Triatomic/Html/Tables/OCS.html>. The book reference is `nisttriatomic`. The masses are from *Atomic Weights and Isotopic Compositions* of the same institute, <https://physics.nist.gov/Comp>, with the book reference `nistisotopes2015`.

## What the numbers are

The rotational constant B of five kinds of the straight molecule O-C-S in the lowest state of its shaking. The first line of each kind stands at two times B, a little lower because the molecule stretches.

## Files

| File | What it holds |
| --- | --- |
| `extract/ocs-constants.csv` | The mass numbers of oxygen, carbon and sulfur, the constant B in megahertz, and its uncertainty in megahertz |
| `extract/masses.csv` | The masses of the seven atoms in u |

The checksum of `OCS.html` in `SHA256SUMS` is the one of our own copy of the page, from which we took the numbers. The server writes a few other characters into the page at each visit, so a new copy has another checksum and the same table.

We changed nothing in the numbers. The table of the institute has more isotopes and more constants, which we left out.

## Uncertainty

- The table gives an uncertainty for each constant, and we copied it. The largest is 0.006 MHz, one part in a million.
- `fetch.py --check` computes the places of the three atoms from three exchanges and tests the balance. It holds to about one part in a thousand. The rest comes from the shaking of the molecule and not from the table.
- The lengths of the bonds that follow from these numbers are means over the lowest state. The ways to them differ by up to 0.8 pm.
