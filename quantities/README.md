# Quantities

This folder holds the quantities with their symbols, one file for each volume, as `quantities/P2.yaml` for P2. `chb` reads all the files as one registry, in the order of their names.

The units check of `chb check` finds the dimension of each symbol of a labelled display, and of each display of a law, a model, a definition, a derivation, an example and an estimate. Then it checks that both sides of each equation have the same dimension.

An entry looks like this:

```yaml
- symbol: E_\mathrm{a}
  name: activation energy
  dim: M L^2 T^-2 N^-1
  unit: J/mol
  home: P2/06-how-fast
```

| Field | Meaning |
| --- | --- |
| `symbol` | the symbol as the text writes it in math, as `c`, `E_\mathrm{a}` or `\xi` |
| `name` | the name of the quantity, in plain words with no formula; `i18n/vi/quantities.yaml` gives it in Vietnamese |
| `dim` | the dimension in the seven base dimensions of ISO 80000: L length, M mass, T time, I electric current, Θ temperature, N amount of substance, J luminous intensity; 1 for a pure number |
| `unit` | the SI unit in the form of `\qty{}{}`, as `mol/m^3` or `J/(mol K)`; 1 or `rad` for a pure number |
| `home` | the volume that defines the quantity, as `P1`, or a chapter folder of it, as `P2/06-how-fast` |
| `chapters` | optional: the other chapter folders where an entry of one chapter holds too, as `[P1/06-an-electron-is-not-a-planet]` |

## How chb finds a symbol

- A symbol with a mark (a dot, a bar, a hat, a tilde or a prime) takes its own entry first, as `\dot{m}` for a mass rate in kg/s. Give it an entry with the mark: `\dot m`, `\bar v`, `\hat x`, `\tilde x` or `v'`. With no entry of its own, it takes the entry of its letter, and a dot is a time derivative: `\dot{x}` is a speed.
- Bold and an arrow do not change the dimension: `\mathbf{F}` and `\vec{F}` are F.
- A subscript that has no entry takes the entry of its letter: `c_1` and `c_\mathrm{max}` are concentrations. Give a subscript its own entry when its dimension differs, as `K_\mathrm{a}` beside `K`.
- A constant of `constants/` needs no entry here: `\varepsilon_0` and `k_\mathrm{B}` come from there.
- One symbol can have more than one entry with different homes, as r for the distance from the nucleus (P1) and for the rate of reaction (P2). A file takes the entry of its own chapter first, then of its volume, then of a prerequisite volume.

A molar quantity has "per mole" in its dimension (N^-1): in this handbook ΔH, ΔS and ΔG of a reaction are molar. An equilibrium constant is a pure number, because each concentration in it is divided by the standard concentration 1 mol/L.

Add the quantities of a chapter in the pull request of the chapter, in the file of the volume. Keep the order of the chapters.
