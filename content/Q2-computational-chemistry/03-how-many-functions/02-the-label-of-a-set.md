---
title: The label of a set
---

STO-3G, 6-31G\*, cc-pVTZ, aug-cc-pVQZ, def2-TZVP. These look like the names of screws in a catalogue, and they work in the same way. Each letter tells you something, and with a pencil you can turn the name into the number of functions.

## Zeta: how many for each shell {#sec:bas-zeta}

The oxygen atom has electrons in the orbitals 1s, 2s and 2p. The smallest set that makes sense has one function for each of these orbitals: one for 1s, one for 2s and three for 2p. A hydrogen atom gets one. This is a *minimal* set, and STO-3G is the best known.

In such a set each atom has one size and cannot change it. But a hydrogen atom next to an oxygen atom has a tighter cloud than a hydrogen atom next to a carbon atom. So give the shell two functions, a tight one and a wide one. More weight on the tight one, and the cloud shrinks. More weight on the wide one, and it swells.

::: definition def:bas-zeta (Double zeta, triple zeta) {lean="none: a word for a number of functions"}
A set has *double zeta* quality if it has two functions for each orbital of the outer shell, and *triple zeta* quality if it has three.
:::

Zeta is the letter $\zeta$, the old sign for the width of such a function. The inner shell usually keeps one bundle, because it does nothing in a reaction. Such a set is called *split*: the outer shell is split into parts, and the inner one is not.

## Taking a label apart {#sec:bas-label}

::: figure fig:bas-label {fig=q2-03-label-taken-apart width=1}
Two labels, taken apart. Above, 6-31G\* in the way of Pople's group: the numbers are bells. Below, aug-cc-pVTZ in the way of Dunning's group: the letters are words.
:::

**The first label counts bells.** In 6-31G\*, before the hyphen stands the inner shell: one bundle of 6 bells. Behind it stands the outer shell: a bundle of 3 bells and a single bell. Two digits mean two functions, so this is double zeta. G is for the bell curves, which are called Gaussians after Gauss. The star adds a set of functions of the next higher kind on each atom except hydrogen and helium. A second star does the same for hydrogen. A plus adds a wide function on each heavy atom, a second plus one on each hydrogen [@wikipediabasis2026].

**The second label counts shells.** In aug-cc-pVTZ, the letters cc mean *correlation consistent*: the set is made for methods that treat how the electrons avoid each other. The p is for *polarized*, V for *valence*, which is the outer shell, and TZ for triple zeta. In place of T there can be D, Q, 5 or 6. The word aug, for *augmented*, adds one wide function of each kind on each atom.

What do the stars and the wide functions do? @sec:bas-leaning tells you. Here we only count them.

## Counting {#sec:bas-count}

A function of the kind s is round, and there is one. The kind p has three directions, d has five, f has seven and g has nine. A set is written as a list of kinds: 3s2p1d means three functions of the kind s, two sets of p and one set of d, together $3 + 2 \times 3 + 1 \times 5 = 14$ functions.

::: figure fig:bas-functions-on-oxygen {fig=q2-03-functions-on-oxygen width=1 interactive=functions-on-oxygen}
The functions on one oxygen atom in the ladder of Dunning, as small clouds seen from one side. Each row is a kind, and each column adds one more shell. The colours are the signs of the function.
:::

| Set | Oxygen | Functions | Hydrogen | Functions | Water |
| --- | --- | --- | --- | --- | --- |
| STO-3G | 2s1p | 5 | 1s | 1 | 7 |
| 6-31G | 3s2p | 9 | 2s | 2 | 13 |
| 6-31G\* | 3s2p1d | 14 | 2s | 2 | 18 |
| cc-pVDZ | 3s2p1d | 14 | 2s1p | 5 | 24 |
| def2-TZVP | 5s3p2d1f | 31 | 3s1p | 6 | 43 |
| cc-pVTZ | 4s3p2d1f | 30 | 3s2p1d | 14 | 58 |
| cc-pVQZ | 5s4p3d2f1g | 55 | 4s3p2d1f | 30 | 115 |

Table: The functions of oxygen, hydrogen and water in seven sets. Counted with five functions of the kind d.

::: example ex:bas-count (The functions of ethanol)
*How many functions has ethanol, $\ce{C2H5OH}$, in cc-pVTZ?*

*Atoms.* Two carbon atoms, one oxygen atom and six hydrogen atoms. Carbon and oxygen stand in the same row of the periodic table, and they get the same kinds of functions.

*The heavy atoms.* $4 + 3 \times 3 + 2 \times 5 + 1 \times 7 = 30$ functions for each of them, together 90.

*The hydrogen atoms.* $3 + 2 \times 3 + 1 \times 5 = 14$ for each of them, together 84.

*Together.* 174 functions. Nearly half of them sit on the hydrogen atoms, which are the smallest atoms in the molecule.

*What it costs.* In STO-3G ethanol has $3 \times 5 + 6 = 21$ functions. A step that grows as $K^4$ takes $(174/21)^4 = 4700$ times longer.
:::

::: figure fig:bas-count-water {fig=q2-03-count-for-water width=1}
Water in five sets, function by function. One dot is one function. The columns are the kinds.
:::

There is a trap in the count. In 6-31G\* some programs use six functions of the kind d in place of five. Water then has 19 functions and not 18, and the energy is a little different. So two programs can disagree about a set with the same name. The number of functions stands near the top of each output, and it is worth a look.

## Three families {#sec:bas-families}

::: figure fig:bas-families {fig=q2-03-families-of-sets width=1}
Three families of sets: who made them, for what, and how you read the size.
:::

The sets of Pople's group are small and old. The paper with the star is from 1972 [@hehre1972]. They are good for a first look, and a huge number of older papers uses them.

Dunning's sets of 1989 have a plan [@dunning1989]. Each step of the ladder adds at once all kinds of functions that lower the energy by about the same amount. So the steps form a regular row, and one can guess where the row ends. @sec:bas-end lives from this.

The sets of Weigend and Ahlrichs, with names that begin with def2, were made for nearly the whole periodic table. They were tested on more than 300 molecules, for the energy of bonds, dipole moments and structures, by HF, by a functional and by MP2 [@weigend2005]. For work with functionals they are a usual choice.

::: figure fig:bas-same-count {fig=q2-03-same-count-two-energies width=1}
The same count and different energies. Water by HF in two sets with 13 functions and in three sets with 24, at one shape. Computed here.
:::

::: example ex:bas-same-count (Thirteen and thirteen)
*3-21G and 6-31G both have 13 functions for water. How different are the energies by HF?*

*The energies.* −75.58541 $E_\mathrm{h}$ in 3-21G and −75.98397 $E_\mathrm{h}$ in 6-31G.

*The difference.* 0.39856 $E_\mathrm{h}$, or $0.39856 \times 2625.5 = 1046$ kJ/mol. This is more than the 974.8 kJ/mol that tear a water molecule into its three atoms [@karton2011].

*The reason.* The inner shell has a bundle of 3 bells in one set and of 6 in the other. A better bundle next to the nucleus lowers the total energy by a lot.

*Does it matter?* For most questions it does not. The inner shell is the same before and after a reaction, so this error cancels. The count is no measure of quality, and the total energy is none either.
:::

## A program that counts {#sec:bas-program}

The list of kinds is a small language, and a program can read it.

```go file=examples/Q2/sets/sets.go region=count
// Count adds up a list of kinds such as "3s2p1d".
// One s is 1 function, one p 3, one d 5, one f 7, one g 9.
func Count(kinds string) (int, error) {
    total := 0
    for i := 0; i+1 < len(kinds); i += 2 {
        many := int(kinds[i] - '0')
        kind := strings.IndexByte("spdfg", kinds[i+1])
        if many < 1 || many > 9 || kind < 0 {
            return 0, fmt.Errorf("cannot read %q", kinds[i:i+2])
        }
        total += many * (2*kind + 1)
    }
    return total, nil
}
```

From the folder `examples`:

```text
$ go run ./Q2/cmd/03-sets
STO-3G     water   7  ethane  16
6-31G      water  13  ethane  30
6-31G*     water  18  ethane  40
cc-pVDZ    water  24  ethane  58
def2-TZVP  water  43  ethane  98
cc-pVTZ    water  58  ethane 144
cc-pVQZ    water 115  ethane 290
```

::: check chk:bas-count
1. Fill the empty places of @fig:bas-check-ethanol.
2. What do the 3, the 1 and the star of 6-31G\* mean?
3. How many functions has one oxygen atom in 6-311G? The kinds are 4s3p.
4. Which of these sets has functions of the kind p on hydrogen: 6-31G\*, 6-31G\*\*, cc-pVDZ, STO-3G?
:::

::: figure fig:bas-check-ethanol {fig=q2-03-check-count-for-ethanol width=0.95}
For question 1 of @chk:bas-count. The functions of ethanol in four sets, with some places left empty.
:::
