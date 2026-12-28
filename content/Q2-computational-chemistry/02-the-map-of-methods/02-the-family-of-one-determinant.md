---
title: The family of one determinant
---

At the bottom of the map stands the method of Hartree and Fock, HF for short. You know it from Q1: all electrons in one determinant, each in an orbital of its own, each in the mean cloud of the others (@def:scf-self-consistent). Q1 went once around the circle with a pencil for two electrons. Now ten electrons go around, and we watch the clock.

## Fifteen rounds for water {#sec:lev-rounds}

The program `water` has everything it needs in two short tables. One holds the overlap, the motion and the pull of the nuclei for each pair of the seven functions of STO-3G. The other one holds the 406 different pushes $(ab\vert cd)$ between two products of functions. A program computed both tables once. After that, no molecule is needed any more, only the tables.

::: figure fig:lev-loop {fig=q2-02-rounds-in-a-loop width=1}
One round. The matrix gives orbitals, the orbitals give a cloud, and the cloud gives the next matrix. The two tables on the left never change.
:::

@fig:lev-loop shows one round, and here it is as a program. The function takes a matrix, finds its orbitals and fills the lowest five of them with two electrons each. This is the cloud. Then it makes the matrix of this cloud, and the energy of the cloud.

```go file=examples/Q2/water/water.go region=round
// Round goes once around: from a matrix to orbitals, to a cloud, to its energy
// and to the next matrix.
func (m *Molecule) Round(f Matrix) (float64, Matrix) {
    _, orbitals := Levels(f, m.Overlap)
    cloud := Cloud(orbitals, m.Pairs)
    next := m.Fock(cloud)
    energy := m.Repulsion
    for a := range cloud {
        for b := range cloud {
            energy += cloud[a][b] * (m.One[a][b] + next[a][b]) / 2
        }
    }
    return energy, next
}
```

The factor $\frac12$ in the sum is an old friend. Each push belongs to two electrons and must not be counted twice (@law:scf-not-a-sum). The nuclei push each other too, and this number, 8.00237 $E_\mathrm{h}$, never changes.

The matrix itself is the part that costs time. Four loops stand inside each other, one for each function in $(ab\vert cd)$.

```go file=examples/Q2/water/water.go region=matrix
// Fock makes the matrix of one electron in the cloud of all of them.
func (m *Molecule) Fock(cloud Matrix) Matrix {
    n := len(cloud)
    f := square(n)
    for a := 0; a < n; a++ {
        for b := 0; b < n; b++ {
            f[a][b] = m.One[a][b]
            for c := 0; c < n; c++ {
                for d := 0; d < n; d++ {
                    f[a][b] += cloud[c][d] * (m.Push(a, b, c, d) - m.Push(a, c, b, d)/2)
                }
            }
        }
    }
    return f
}
```

`Push(a, b, c, d)` is what a cloud does to an electron, and half of `Push(a, c, b, d)` is what equal spins save. Both take their number from the table.

Now go around until nothing changes. The start is a molecule in which no electron feels any other.

```go file=examples/Q2/water/water.go region=loop
// Settle goes around until two energies differ by less than stop. It gives
// the energy of the start (round 0) and after each round, and the last matrix.
func (m *Molecule) Settle(stop float64, most int) ([]float64, Matrix, error) {
    energy, f := m.Round(m.One) // at the start no electron feels another one
    energies := []float64{energy}
    for round := 1; round <= most; round++ {
        energy, f = m.Round(f)
        energies = append(energies, energy)
        if math.Abs(energy-energies[round-1]) < stop {
            return energies, f, nil
        }
    }
    return energies, f, fmt.Errorf("not at rest after %d rounds", most)
}
```

The whole program is in the folder `examples/Q2/water` of the repository of this book. From the folder `examples` you start it with the first line, and it prints the rest:

```text
$ go run ./Q2/cmd/02-water
round  energy in hartree  above the end in kJ/mol
    0         -73.285796               4348.57169
    1         -74.828125                299.18762
    2         -74.935488                 17.30711
    3         -74.941478                  1.58104
    4         -74.941972                  0.28338
    5         -74.942056                  0.06266
    6         -74.942074                  0.01446
    7         -74.942079                  0.00336
    8         -74.942080                  0.00078
    9         -74.942080                  0.00018
   10         -74.942080                  0.00004
   11         -74.942080                  0.00001
   12         -74.942080                  0.00000
   13         -74.942080                  0.00000
   14         -74.942080                  0.00000
   15         -74.942080                  0.00000
levels [-20.263 -1.210 -0.548 -0.437 -0.388 0.478 0.588]
```

::: example ex:lev-water-rounds (Water in STO-3G, round by round)
*What does each round bring?*

*The start.* Without any push between the electrons, all of them sit much too close to the oxygen nucleus. The energy of this cloud is −73.28580 $E_\mathrm{h}$, and this is 4349 kJ/mol above the end. No chemist would call it water.

*The first rounds.* One round brings the energy to −74.82813 and the distance to the end to 299 kJ/mol. The next one leaves 17.3, the next 1.6, the next 0.28 kJ/mol. In the beginning each round divides the rest by more than ten.

*The last rounds.* From round 4 on each round divides the rest by four to five. After fifteen rounds two energies differ by less than $10^{-10}$ $E_\mathrm{h}$, and the program stops at −74.94208 $E_\mathrm{h}$.

*Compare.* The page of the Crawford Programming Projects, from which the shape was taken, prints −74.942079928192 $E_\mathrm{h}$ [@crawfordh2o2026]. Ours is −74.9420799282.

*What was left out.* Everything that a better set and a better method would bring. In a set of 201 functions HF reaches −76.067 $E_\mathrm{h}$ for nearly the same shape. The rounds are exact to ten digits for a question that is wrong in the second digit.
:::

::: figure fig:lev-rounds {fig=q2-02-rounds-of-water width=1 interactive=rounds-of-water}
The distance of the energy from its end, after each round, on a scale where one step down is a factor of ten. The straight line from round 4 on means that each round takes away the same share of the rest. HF/STO-3G, computed with the program of this section.
:::

A straight line on such a scale means the same share each time. It also gives you an estimate of the time that is left. If four rounds have divided the rest by about 350, the next four will do the same. Larger programs mix the matrices of the last few rounds, and this makes the rounds fewer.

## Where does the time go? {#sec:lev-where-time}

Seven functions are a small job. How fast does it grow? The number of different integrals follows from counting pairs of pairs.

::: example ex:lev-integrals (How many integrals?)
*How many different $(ab\vert cd)$ do $K$ functions have?*

*Step 1.* The product $ab$ is the same as $ba$. So there are $P = K(K+1)/2$ different products. For $K = 7$ this is 28.

*Step 2.* The push of two products does not ask which one is first. So there are $P(P+1)/2$ different pushes. For $P = 28$ this is $28 \times 29/2 = 406$.

*Larger sets for the same molecule.* cc-pVDZ has 24 functions and 45 150 integrals, cc-pVTZ has 58 and 1.46 million, and cc-pVQZ has 115 and 22.2 million.

*Check.* For large $K$ the number comes close to $K^4/8$. With $K = 115$ this gives 21.9 million, and the exact count is 22.2 million.

*What was left out.* In a long molecule most products $ab$ are empty, because the two functions are far apart. Good programs skip them. So a long chain costs less than this count says.
:::

Twice as many functions, sixteen times as many integrals. Does the clock agree? We ran HF for the water molecule in sets of different size. One run took 5.7 s with 58 functions, 34 s with 115 and 763 s with 201. The first step has the power 2.6, and the second one 5.6. So neither of them is 4. A small job spends much of its time on other things. And the largest set holds functions with more nodes, whose integrals are more work for each number. The count is a good first guess, and the clock has the last word. @sec:lev-chains measures again, with one set and a growing molecule.

## Cheaper still: numbers in place of integrals {#sec:lev-semiempirical}

If the integrals cost so much, why not leave most of them out? You throw away all those that reach over more than two atoms. You replace the others by short formulas with constants for each element, and you choose the constants so that known molecules come out well.

::: definition def:lev-semiempirical (Semiempirical method) {concept=semiempirical-method lean="none: a kind of method"}
A **semiempirical method** has the form of a method of one determinant, but most integrals are left out or replaced by short formulas. The constants in these formulas are fitted to known molecules.
:::

The one that we use is GFN2-xTB. It was made for structures and for the weak pull between molecules, for systems of about a thousand atoms, and its constants reach up to the element radon [@bannwarth2019]. Its price is so low that Chapter 7 can afford thousands of shapes with it. Its risk is also plain. It was fitted, and far away from the molecules of the fit nobody can promise anything.

## What one determinant never sees {#sec:lev-not-seen}

You can give HF as many functions as you like. One thing it will never find, because its picture has no place for it.

::: figure fig:lev-mean-cloud {fig=q2-02-mean-cloud-and-real-push width=1}
Left, the picture of one determinant: an electron feels the mean cloud of the other one, and the cloud does not care where the electron is. Right, what electrons do: when one is on the left, the other one is more often on the right.
:::

Two electrons keep out of each other's way at every moment (@fig:lev-mean-cloud). In the mean cloud they do so only on average, and so they meet too often and the energy comes out too high. The rest that is missing is the correlation energy (@def:mis-correlation-energy), about 1 to 2 eV for each pair (@sec:mis-count-pairs). For a bond that breaks this is a large part of the answer. The next two sections are about two roads to it.

There are molecules for which one determinant is not a coarse picture but the wrong one. When a bond is stretched far, two determinants are equally good, and the molecule needs both.

::: law law:lev-one-determinant (When one determinant may start) {lean="none: a rule of good practice and no statement of mathematics"}
A method that starts from one determinant may be used when one determinant is by far the largest part of the answer. This holds for most molecules with full pairs near their own shape. It does not hold for a bond that is stretched far, for two electrons that sit apart and share no bond, and for many compounds of the metals from scandium to copper.
:::

The review of Bursch and others gives the same warning for functionals, with the metals of the first row as the case to look out for [@bursch2022]. A small gap between the highest filled and the lowest empty level is a sign that you should check.

::: check chk:lev-missing
1. Which of the five things in @fig:lev-missing does one determinant contain?
2. After round 5 the rest is 0.063 kJ/mol. About how large is it two rounds later, if each round divides it by 4.3?
3. How many different integrals do 20 functions have? And 40? By which factor does the number grow?
:::

::: figure fig:lev-missing {fig=q2-02-check-what-is-missing width=0.95}
For question 1 of @chk:lev-missing. Five things that electrons do. Which of them are in one determinant?
:::
