---
title: Nine levels and nine prices
---

**A lab on paper.** You need squared paper, a ruler and a calculator. A program computed the levels, and the prices are measured. No person has done this lab for us yet.

## The question {#sec:scf-data-question}

The theorem of Koopmans says that the first electron costs $-\varepsilon$ of the highest level that has an electron. Is this true for nine atoms, and where is it worst?

::: lab lab:scf-the-price-of-an-electron (Nine levels and nine prices) {kind=data data=atoms-hf}

**The table.** $-\varepsilon$ is from one determinant with the set cc-pV5Z. The orbitals of the two directions of spin may differ. The measured numbers are first ionization energies [@kramida2024]. All are in $E_\mathrm{h}$.

| Atom | $-\varepsilon$ | Measured | Ion computed anew |
| --- | --- | --- | --- |
| He | 0.918 | 0.904 | 0.862 |
| Li | 0.196 | 0.198 | 0.196 |
| Be | 0.309 | 0.343 | 0.296 |
| B | 0.319 | 0.305 | 0.296 |
| C | 0.439 | 0.414 | 0.397 |
| N | 0.571 | 0.534 | 0.511 |
| O | 0.522 | 0.500 | 0.442 |
| F | 0.680 | 0.640 | 0.575 |
| Ne | 0.850 | 0.792 | 0.722 |

**Your work.**

1. **A guess first.** Where does the theorem do worst: at the smallest atom, in the middle, or at the end?
2. **The graph.** Draw the measured price to the right and $-\varepsilon$ up, both from 0 to 1. Draw the line on which both are equal.
3. **The line.** Lay a ruler through zero and through the middle of your points. What is its slope?
4. **The worst atom.** Divide $-\varepsilon$ by the measured price for each atom. Which one is farthest from 1? On which side?
5. **The dip.** From nitrogen to oxygen the price goes down. Does the theorem know this?
6. **The last column.** Here the ion was computed again, with orbitals of its own. This removes one of the two errors of the theorem. Are the numbers better? On which side are they all?
7. **Your verdict.** Write three sentences: how good, on which side, and why the more careful way is not the better one.

:::

## Compare {#sec:scf-data-compare}

Do your own work first.

- **The line.** The slope is about 1.04. The theorem asks a little too much, by about 4 percent.
- **The worst atom.** Beryllium, with 0.90, and it is on the other side. All atoms from boron to neon lie between 1.04 and 1.07.
- **The dip.** Yes: 0.571 and 0.522. In oxygen the fourth 2p electron has to share its orbital with another one, and the determinant knows the push that this costs.
- **The last column.** All nine numbers are *too small*. For boron, carbon and nitrogen they are better than the theorem. For helium, beryllium, oxygen, fluorine and neon they are worse.

**The reason.** The ion computed anew has only one error left. The average cloud does not see how two electrons keep out of each other's way. The atom has more pairs than the ion, so it is the atom that lies too high, and the price comes out too small. The theorem has a second error of the opposite sign, because it does not let the other electrons move closer. The two errors nearly cancel.

And beryllium? Its two outer electrons have the 2p orbitals close by, and they can use them to keep apart. So the average cloud misses more there than in the other light atoms. Chapter 14 comes back to this atom.

**What the data cannot tell.** They are nine atoms with one electron taken from the outside. For a molecule, or for an electron from deep inside, the two errors have other sizes. In @exr:scf-prices-of-water you test it.

**What would you measure next?** Take an electron out of the 1s orbital of neon. The theorem gives 32.77 $E_\mathrm{h}$, or 892 eV. All other electrons then feel a nucleus that is stronger by nearly one charge. Do you expect the measured price to be above or below?
