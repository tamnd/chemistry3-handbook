---
title: The hydrogens that nobody wrote
---

The program has read `CCO`. It holds three atoms and two bonds. If you ask it now for the formula, it can only say $\ce{C2O}$. Six atoms are missing, two thirds of the molecule. Nobody wrote them, because everybody knows that they are there. How do you tell a program what everybody knows?

## Count the hands {#sec:gph-missing-hands}

You do it in your head when you read a line drawing. A corner with two lines needs two hydrogens, since carbon has four bonds. Volume F4 has the rule for lines of SMILES: a reader adds hydrogens to an atom until it has its usual number of bonds (@sec:smi-hydrogen). A program needs two things for it. It needs the usual numbers as a table, and it needs the number of bonds that each atom has already.

::: figure fig:gph-usual-bonds {fig=f5-11-usual-bonds width=0.95}
The usual numbers of bonds in this chapter. Sulfur and phosphorus have more than one, and the program takes the first that is large enough.
:::

The second thing comes from the list of bonds. Go through it once, and give the order of each bond to both of its ends. @fig:gph-add-hydrogens does it for acetone.

::: figure fig:gph-add-hydrogens {fig=f5-11-add-the-hydrogens width=1}
Acetone in three steps: count the bonds of each atom, with 2 for the double bond; fill up to the usual number; add everything to the formula.
:::

::: algorithm alg:gph-fill (Hydrogens for each atom)
1. Give each atom a counter that shows 0.
2. For each bond, add its order to the counters of both of its atoms.
3. For each atom, take the smallest usual number that is not less than its counter.
4. The difference is the number of its hydrogens.
5. If no usual number is large enough, stop with a message.
:::

Atom 2 of acetone has a single bond to atom 1, another to atom 3 and a double bond to the oxygen. Its counter shows $1 + 1 + 2 = 4$, so no hydrogen is missing. Atoms 1 and 3 have one bond each and get three hydrogens each. The oxygen has 2 and gets none. The formula is $\ce{C3H6O}$.

## Small letters {#sec:gph-small-letters}

In a flat ring as in benzene no bond is single and none is double, so the line has small letters and no signs (@sec:smi-small). What does the program do with them? If it takes the bond between two small letters as a single one, a carbon of benzene has two bonds and seems to miss two hydrogens. It has only one.

::: figure fig:gph-small-letters {fig=f5-11-flat-lines-small-letters width=1}
Six large letters and six small ones. A small carbon spends one of its four bonds on the ring as a whole, so one hydrogen less is missing.
:::

The missing one went into the ring. Each carbon of benzene gives one electron to a cloud that belongs to all six. So we count one bond more for each small carbon. With this, `c1ccccc1` gives $\ce{C6H6}$ and `C1CCCCC1` gives $\ce{C6H12}$.

For nitrogen, oxygen and sulfur we must be careful. The nitrogen of pyridine, `c1ccncc1`, has two bonds and gives one electron to the cloud, as carbon does. That makes three, and it carries no hydrogen. In caffeine a nitrogen with a small letter can have three neighbours, and then its three bonds are used already. The oxygen of a flat ring has two neighbours and needs no more. So the program adds the extra one only where there is still room for it.

::: example ex:gph-caffeine (Caffeine by hand)
The line `Cn1cnc2c1c(=O)n(C)c(=O)n2C` has 14 letters, so there are 14 atoms besides hydrogen. Thirteen bonds come from the letters after the first, and two from the pairs of digits. That makes 15.

| Atoms | Bonds counted | Hydrogens for each |
| ------------------ | -- | -- |
| C 1, C 10, C 14 | 1 | 3 |
| C 3 | 2, and 1 for the ring | 1 |
| C 5, C 6 | 3, and 1 for the ring | 0 |
| C 7, C 11 | 4, with the double bond to O | 0 |
| N 2, N 9, N 13 | 3 | 0 |
| N 4 | 2, and 1 for the ring | 0 |
| O 8, O 12 | 2 | 0 |

There are $3 \times 3 + 1 = 10$ hydrogens. The atoms in the line are 8 C, 4 N and 2 O. So the formula is $\ce{C8H10N4O2}$, as on the label of the jar.
:::

## Fill and count in Go {#sec:gph-fill-in-go}

The table of the usual numbers is a map with a slice for each element. The function `missing` answers for one atom.

```go file=examples/F5/graph/hydrogens.go region=usual
// usual has the numbers of bonds that an atom without a charge has in most molecules.
var usual = map[string][]int{
    "C": {4}, "N": {3}, "O": {2}, "S": {2, 4, 6}, "P": {3, 5},
    "F": {1}, "Cl": {1}, "Br": {1}, "I": {1},
}

// missing gives how many hydrogens an atom takes that has so many bonds already.
func missing(atom Atom, bonds int) (int, error) {
    for _, n := range usual[atom.Name] {
        if atom.Flat && n > bonds {
            return n - bonds - 1, nil // one more for its part in the flat ring
        }
        if n >= bonds {
            return n - bonds, nil
        }
    }
    return 0, fmt.Errorf(tooMany, atom.Place, atom.Name, bonds, atom.Name)
}
```

The line with `Flat` is for the small letters. If there is room (`n > bonds`), one hydrogen less is missing.

Now follow the five steps of @alg:gph-fill in the function `fill`. It gets the molecule by a pointer, because it writes the hydrogens into it.

```go file=examples/F5/graph/hydrogens.go region=fill
// fill gives each atom its hydrogens. It works on the molecule itself.
func fill(m *Molecule) error {
    if err := twice(m); err != nil {
        return err
    }
    bonds := make([]int, len(m.Atoms))
    for _, bond := range m.Bonds {
        bonds[bond.A] = bonds[bond.A] + bond.Order
        bonds[bond.B] = bonds[bond.B] + bond.Order
    }
    for i, atom := range m.Atoms {
        n, err := missing(atom, bonds[i])
        if err != nil {
            return err
        }
        m.Atoms[i].Hydrogens = n
    }
    return nil
}
```

Before it begins, it calls `twice`. That function looks for an atom that is joined to itself and for two atoms that are joined two times. Digits make this possible: `C1C1` would join the same two atoms again.

The formula is a count of names, as in Chapter 1. Carbon comes first, then hydrogen, then the others by the alphabet (@def:sym-hill).

```go file=examples/F5/graph/hydrogens.go region=formula
// Formula writes the formula: carbon, hydrogen, and the others by the alphabet.
func Formula(m Molecule) string {
    count := map[string]int{}
    for _, atom := range m.Atoms {
        count[atom.Name]++
        count["H"] = count["H"] + atom.Hydrogens
    }
    text := ""
    for _, name := range []string{"C", "H", "Br", "Cl", "F", "I", "N", "O", "P", "S"} {
        if count[name] > 0 {
            text = text + name
        }
        if count[name] > 1 {
            text = text + strconv.Itoa(count[name])
        }
    }
    return text
}
```

The word `strconv.Itoa` turns a whole number into text. The program leaves the 1 out, as you do.

Note what happened here. In Chapter 1 a formula went in and a list of atoms came out. Now a list of atoms goes in and a formula comes out. If you hand this formula to the parser of Chapter 1, you get the molar mass. You will do that in @lab:gph-fifty-lines.

**Break it.** Forget the order of the bond, and add 1 for each bond in place of `bond.Order`. For ethanol nothing changes. For acetone the program now finds $\ce{C3H8O}$, and that is the formula of propan-2-ol. A formula that belongs to a real molecule is the worst kind of wrong answer, because nobody looks at it twice.

## Where the rule ends {#sec:gph-rule-ends}

The table has the numbers for atoms *without a charge*, and for *most* molecules. In the ammonium group $\ce{-NH3+}$ of an amino acid in water, nitrogen has four bonds. SMILES then uses square brackets, and in them the hydrogens are written: `[NH3+]CC(=O)[O-]`. Our small reader refuses this line at the first sign. That is better than a guess.

It also refuses an atom with too many bonds. For `CC(C)(C)(C)C` the message is:

```text
position 2: this C has 5 bonds, more than C has in most molecules
```

But it cannot see that a letter was forgotten. If you leave out a `C` in a long chain, each atom still gets its hydrogens, and the formula is clean. It is only the formula of another molecule. The rule fills up whatever you give it.

::: figure fig:gph-check-hydrogens {fig=f5-11-check-hydrogens width=0.95}
For the check: paracetamol as points and lines, with a number at each atom. The hydrogens are left out, and the circle stands for the flat ring.
:::

::: check chk:the-hydrogens-that-nobody-wrote
1. How many hydrogens belong to the atoms 1, 4, 5 and 6 in @fig:gph-check-hydrogens? What is the formula of paracetamol?
2. What does the program find for the line `N`, for `S` and for `Cl`?
3. Why does the nitrogen in `c1ccncc1` get no hydrogen, and the one in `C1CCNCC1` get one?
4. Somebody types `CC(C)(C)(C)C` and gets a message. Somebody else types `CCCO` and wanted butan-1-ol. Who has the bigger problem?
:::
