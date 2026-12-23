# Citation

Calculated for Chemistry 3.0 with the program `fetch.py` of this folder, which needs only Python. Nobody measured these numbers.

## What the numbers are

The chance to find the size of the momentum of the electron in the lowest state of a hydrogen atom in an interval. The formula is $32p^2/(\pi(1+p^2)^4)$ with $p$ in units of $\hbar/a_0$, which is $1.993\times10^{-24}$ kg m/s. It is the square of the function of the lowest state, written as a sum of travelling waves. The nucleus is taken as a fixed point, and relativity is left out.

A measurement exists: B. Lohmann and E. Weigold, *Physics Letters A* **86**, 139 (1981), doi:[10.1016/0375-9601(81)90851-3](https://doi.org/10.1016/0375-9601(81)90851-3). We know its title only, and none of its points is here.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program that made it.

| Column | What it holds |
| --- | --- |
| `from_hbar_per_a0` | The lower end of the interval, in units of $\hbar/a_0$ |
| `to_hbar_per_a0` | The upper end. It is empty for the last line, which has no upper end |
| `chance_percent` | The chance of the interval in percent |

## Uncertainty

- The numbers are rounded to 0.01 percent. The program calculates each area in two ways, by adding strips and by a closed form, and compares them.
- A real nucleus moves a little. This changes the unit of the momentum by one part in two thousand.
