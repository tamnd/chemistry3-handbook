---
title: Two lists
---

You draw ethanol on a sheet of paper: two carbons and an oxygen, joined by two lines. A friend is on the telephone and wants to draw the same molecule. He cannot see your sheet. What do you tell him?

"The first carbon is on the left" does not help. If he draws it on the right, it is still ethanol. The angle on your paper does not matter, nor does the length of the lines. After some tries you end up with two things. You say which atoms there are, and you say which of them are joined. To say the second thing you need names for the atoms, because "the carbon" could be either of the two. The simplest names are numbers.

## A molecule for the telephone {#sec:gph-telephone}

@fig:gph-drawing-graph-table does this for ethanol. The hydrogens are left out, as in every line drawing. They come back in @sec:gph-missing-hands.

::: figure fig:gph-drawing-graph-table {fig=f5-11-drawing-graph-table width=1}
Ethanol three times: as a line drawing, as numbered points and lines, and as a table. The table has no shape, and nothing was lost that the other two say about the bonds.
:::

In Volume F4 you met this way of writing under the name of a molecular graph (@def:smi-graph), with discs and lines beside it to look at. A program has nothing to look at. So we say exactly what it holds.

::: definition def:gph-graph (A graph as two lists) {lean="none: a way to write a molecule down"}
A molecule is written as two lists. The *list of atoms* gives each atom a number and the symbol of its element. The *list of bonds* has one row for each bond: the numbers of its two atoms, and the *order* of the bond, which is 1 for a single, 2 for a double and 3 for a triple bond.
:::

Which atom gets the number 1? You are free to choose. The friend must only use the same numbers in both lists. This freedom looks harmless now. In @sec:gph-two-orders it will be the reason for all our trouble.

::: figure fig:gph-two-lists {fig=f5-11-two-lists-side-by-side width=1}
The two lists for acetone. Atom 2 is in three rows of the right-hand list, so it has three neighbours. The row with order 2 is the double bond to the oxygen.
:::

Now go the other way. Cover the drawing in @fig:gph-two-lists and take only the lists. Put four dots anywhere on a sheet, write the numbers and the symbols beside them, and draw a line for each row. Your lines may cross and look odd. Pull the dots into a better place, as if the lines were rubber bands, and acetone appears. So you can write any drawing as two lists and draw it again from the lists.

## Who are my neighbours? {#sec:gph-neighbours}

The list of bonds is short, but it is slow to use. Suppose that you stand on atom 2 and want to know where you can go. Then you must read the whole list, since a bond of atom 2 can be in any row, on the left side or on the right one. So a program makes a third list out of the second.

The **table of neighbours** has one row for each atom, and in the row are the numbers of all atoms that it is joined to. @fig:gph-neighbours has the one for acetone.

::: figure fig:gph-neighbours {fig=f5-11-neighbours-of-each width=0.95}
The table of neighbours of acetone. Each bond stands in it two times, once in the row of each of its ends.
:::

Each bond has two ends, so it gives two entries. Three bonds make six entries. This is a good check when you make such a table by hand: count the entries, and half of them must be the number of bonds. If the count is odd, you forgot one side of a bond.

::: example ex:gph-ethanol (Same formula, other neighbours)
Two lines of SMILES, `CCO` and `COC`, are both $\ce{C2H6O}$. We number the letters from the left to the right.

| Atom | in `CCO` | its neighbours | in `COC` | its neighbours |
| -- | -- | ------ | -- | ------ |
| 1 | C | 2 | C | 2 |
| 2 | C | 1, 3 | O | 1, 3 |
| 3 | O | 2 | C | 2 |

The rows have the same numbers. Only the symbols differ: in the first molecule the atom in the middle is a carbon, and in the second it is the oxygen. The first is ethanol, a liquid. The second is dimethyl ether, a gas in a warm room. The formula cannot tell them apart, and the table can.
:::

## The lists in Go {#sec:gph-lists-in-go}

In the program each list is a slice, and each row is a `struct` as in Chapter 2. An atom has a name and three more boxes that we need later. A bond has two numbers and its order.

```go file=examples/F5/graph/graph.go region=molecule
// Atom is one atom of a molecule.
type Atom struct {
    Name      string // the symbol of its element
    Flat      bool   // true when the line has a small letter for it
    Hydrogens int    // the hydrogens that nobody wrote
    Place     int    // where it stands in the line, counted from 1
}

// Bond joins the atoms number A and B. Order is 1, 2 or 3.
type Bond struct {
    A, B, Order int
}

// Molecule is two lists: the atoms, and the bonds between them.
type Molecule struct {
    Atoms []Atom
    Bonds []Bond
}
```

The whole program is in the folder `examples/F5/graph` of the repository of this book. `Atoms []Atom` is a slice of atoms, and `Bonds []Bond` is a slice of bonds. These two lines are the whole molecule. There is no place for an angle, a length or a picture.

One thing needs care. On paper we count atoms from 1, as chemists do. In a slice the first place has the number 0. So atom 2 of the drawing stands at place 1 of the slice. The program keeps its own count inside and adds 1 only when it prints.

Now the table of neighbours. The function goes through the bonds once and writes each bond on both sides.

```go file=examples/F5/graph/graph.go region=neighbours
// Neighbours gives for each atom the numbers of the atoms that it is joined to.
func Neighbours(m Molecule) [][]int {
    near := make([][]int, len(m.Atoms)) // one empty list for each atom
    for _, bond := range m.Bonds {
        near[bond.A] = append(near[bond.A], bond.B)
        near[bond.B] = append(near[bond.B], bond.A)
    }
    return near
}
```

`make([][]int, len(m.Atoms))` makes a slice with a given number of places, here one empty list for each atom. Then comes the loop. For the bond between C 2 and O 3 the first line of the loop writes the oxygen into the row of the carbon, and the second line writes the carbon into the row of the oxygen. @fig:gph-written-twice shows this step.

::: figure fig:gph-written-twice {fig=f5-11-bond-written-twice width=1}
One bond, two lines of the program, two entries in the table. Each line is for one end of the bond.
:::

Run it from the folder `examples`. The first lines of the output are the two molecules of @ex:gph-ethanol. The number of rings stands there too, and we will earn it later.

```text
go run ./F5/cmd/11-read

CCO C2H6O rings: 0
  1 C: 2
  2 C: 1 3
  3 O: 2
COC C2H6O rings: 0
  1 C: 2
  2 O: 1 3
  3 C: 2
```

**Break it.** Suppose that somebody in a hurry forgets the second line of the loop. The program runs. For ethanol it prints 2 behind atom 1, 3 behind atom 2, and nothing behind atom 3. That looks like a table. But the oxygen now has no neighbour, although the carbon has it as one. On such a table you can walk from atom 1 to atom 3 and never come back. You find the mistake with the check from above: two bonds must give four entries, and here are two.

## What the lists do not say {#sec:gph-not-said}

A list of atoms and a list of bonds are not much. They know nothing about the angle at the oxygen, about left and right hands, about the boiling point or about the smell. When you need one of these, you must bring it from somewhere else, and Chapter 12 shows where to look.

What the lists do have is enough for many questions. What is the formula? Which rings are there? Is there an oxygen beside a carbon that has a double bond to another oxygen? In a database with a hundred million molecules nobody looks at drawings. Programs go through lists like these.

::: figure fig:gph-check-table {fig=f5-11-check-table width=0.8}
For the check: a table of neighbours for four atoms. The sign = stands before a neighbour at the other end of a double bond.
:::

::: check chk:two-lists
1. Draw the molecule of @fig:gph-check-table. You find it in every kitchen. What is it?
2. Make the table of neighbours for propan-2-ol, `CC(C)O`. How many entries must it have?
3. A table has 21 entries. What do you know at once?
4. Your friend numbers the atoms of ethanol from the oxygen on: O 1, C 2, C 3. Write his table. Is it wrong?
:::
