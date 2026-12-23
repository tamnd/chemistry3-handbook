---
title: From a line to a graph
---

Menthol, the cool taste of peppermint, stands in a database as `CC(C)C1CCC(C)CC1O`. Read it with your finger, one sign after the other. Two letters are simple. Then a bracket opens, and you know from Chapter 1 what that means: something has to wait. But what waits here is no list of counts. It is an atom.

## A finger and a pile {#sec:gph-finger}

When you read such a line by hand, your finger always stands on one atom. This is the atom to which the next letter will be joined. After most letters the finger moves on to the new atom. A bracket says: remember this atom, because we will come back to it.

@fig:gph-branch does it for acetone, `CC(C)=O`. The number of the atom goes on a pile when the bracket opens. When it closes, the finger goes back to the atom on the top of the pile.

::: figure fig:gph-branch {fig=f5-11-branch-on-the-pile width=1}
The line `CC(C)=O` in five steps. The blue ring is the finger, and the pile on the right has the atom that waits. After the closing bracket the finger is back at atom 2.
:::

In Chapter 1 a list of atoms lay on the pile, and here it is one number. But the reason is the same. A bracket opens inside something that is not finished yet, and branches can have branches. What was opened last must be finished first (@def:hlo-stack).

A digit is different. It does not wait on a pile, because rings may cross. In naphthalene, `c1ccc2ccccc2c1`, the 2 opens after the 1 and closes before it. In caffeine the 2 opens after the 1, too, but the 1 closes first. So each digit has a place of its own, as a coat has at a cloakroom. The first person with number 1 leaves an atom there. The second one with number 1 picks it up, and the two atoms are joined.

::: figure fig:gph-digit-waits {fig=f5-11-digit-waits width=1}
The ring of menthol closes. The first `1` leaves atom 4 at the place for 1. The second `1` comes when the finger is at atom 10, and the bond 10 to 4 closes the ring.
:::

Now all the rules on one card. They are for a small part of SMILES, and @fig:gph-six-signs has the signs in a table.

::: algorithm alg:gph-read (Two lists from a line)
1. *Letter:* write a new atom into the list of atoms. If the finger is on an atom, write a bond between the two. Put the finger on the new atom.
2. *`=` or `#`:* the next bond has the order 2 or 3. All others have the order 1.
3. *`(`:* put the number of the finger's atom on the pile.
4. *`)`:* take the top number off the pile, and put the finger on this atom.
5. *Digit:* if its place is empty, leave the finger's atom there. If an atom lies there, write a bond between it and the finger's atom, and clear the place.
6. *Dot:* lift the finger. The next letter begins a new piece, without a bond.
:::

At the end the pile must be empty, and no atom may be left at the places of the digits.

::: figure fig:gph-six-signs {fig=f5-11-six-signs width=1}
The six kinds of signs beside the letters. The large letters are C, N, O, S, P, F, Cl, Br and I, and the small ones are c, n, o and s.
:::

Go through menthol with the card. @fig:gph-read-the-line has the state after ten signs. On the site you can go forwards and backwards.

::: figure fig:gph-read-the-line {fig=f5-11-read-the-line width=1 interactive=read-the-line}
Menthol after ten signs of 17. Seven atoms and six bonds are written down, the finger is at atom 7, and atom 4 waits for the second `1`.
:::

When the line is over, there are 11 atoms and 11 bonds. Ten of the bonds came from letters, and one came from the pair of ones. That is always so. Each letter after the first gives one bond, and each pair of equal digits gives one more. Keep this in mind for @sec:gph-walk.

## The same card in Go {#sec:gph-card-in-go}

What does the program have to remember while it reads? Exactly what lies on your table: the finger, the order of the next bond, the pile, and the places of the digits.

```go file=examples/F5/graph/read.go region=hand
// hand is what the program holds while it reads.
type hand struct {
    last    int          // the atom at which we stand
    order   int          // the bond that comes next: 1, 2 or 3
    pile    []int        // the atoms at which a bracket was opened
    waiting map[rune]end // the ring numbers that wait for their partner
}

// end is one end of a bond whose other end is still to come.
type end struct {
    atom, order int
}
```

`last` is the finger. `waiting` is a map: on the left the digit, on the right the atom that lies there. If the bond sign stands before the digit, its order must be kept too, so `end` has two numbers.

Before we can write a bond, one new thing is needed. When a function gets a molecule, it gets a *copy* of the two lists. If it adds a bond, the bond is on the copy, and the first molecule never hears of it. A **pointer** says where the first molecule is, so that the function works on the same molecule and not on a copy. The star in `*Molecule` makes the difference:

```go file=examples/F5/graph/graph.go region=join
// join writes a new bond into the molecule.
func join(m *Molecule, a, b, order int) {
    m.Bonds = append(m.Bonds, Bond{A: a, B: b, Order: order})
}
```

The one who calls this function writes `join(&m, 1, 2, 1)`, and the sign `&` stands for "the molecule itself". `append` puts the new row at the end of the list of bonds.

Now the card itself. `step` reads what stands at one place and gives the next place. Each `case` is one line of the card, and the last one, `default`, is the letter.

```go file=examples/F5/graph/read.go region=step
// step reads what stands at place i and gives the next place.
func step(m *Molecule, now *hand, signs []rune, i int) int {
    switch signs[i] {
    case '(': // this atom waits on the pile
        now.pile = append(now.pile, now.last)
    case ')': // back to the atom that waited
        now.last = now.pile[len(now.pile)-1]
        now.pile = now.pile[:len(now.pile)-1]
    case '=':
        now.order = 2
    case '#':
        now.order = 3
    case '.': // a new piece begins, with no bond
        now.last = nobody
    case '1', '2', '3', '4', '5', '6', '7', '8', '9':
        closeRing(m, now, signs[i])
    default:
        return addAtom(m, now, signs, i)
    }
    return i + 1
}
```

`now.last` is the finger, and `nobody` is a number that no atom has, −1. The pile works as in Chapter 1, with `append` for "put on top" and `len(now.pile)-1` for the top.

A letter needs a few more lines. The function `symbol` finds out how long the symbol is, since `Cl` has two letters and `C` has one. We do not print it here.

```go file=examples/F5/graph/read.go region=atom
// addAtom reads one atom, joins it to the last one, and gives the next place.
func addAtom(m *Molecule, now *hand, signs []rune, i int) int {
    name, flat, next := symbol(signs, i)
    m.Atoms = append(m.Atoms, Atom{Name: name, Flat: flat, Place: i + 1})
    newest := len(m.Atoms) - 1
    if now.last != nobody {
        join(m, now.last, newest, now.order)
    }
    now.last = newest
    now.order = 1
    return next
}
```

And the digit with its place at the cloakroom:

```go file=examples/F5/graph/read.go region=ring
// closeRing meets a ring number. The first one waits, and the second one makes a bond.
func closeRing(m *Molecule, now *hand, number rune) {
    first, waits := now.waiting[number]
    if waits {
        join(m, first.atom, now.last, max(first.order, now.order))
        delete(now.waiting, number)
    } else {
        now.waiting[number] = end{atom: now.last, order: now.order}
    }
    now.order = 1
}
```

If you ask a map for a name, you can take a second answer with it. `waits` is `true` when something lies there. `delete` takes it away, so that the same digit can be used again for another ring. `max` takes the larger of two numbers: when one end says "double" and the other says nothing, the bond is double.

The function `Read` calls `step` until the line is over. For acetone the program gives:

```text
CC(C)=O C3H6O rings: 0
  1 C: 2
  2 C: 1 3 4
  3 C: 2
  4 O: 2
```

Compare it with @fig:gph-neighbours. It is the same table.

**Break it.** Look at the line `now.order = 1` in `addAtom`. It looks like a small thing, and you could forget it. Then ethanol, acetone and sugar still come out right, because in these lines nothing follows a double bond. Now take propene, `C=CC`. The sign makes the first bond double, and nobody sets the order back. So the second bond is double, too. The program writes two double bonds and the formula $\ce{C3H4}$, and the right one is $\ce{C3H6}$. It says no word about it. A program that was tested with three molecules can still be wrong for the fourth.

## A line that it refuses {#sec:gph-refuses}

Real lines have more signs than ours. Square brackets hold charges and hands, `%10` is ring number ten, and there are signs for the two sides of a double bond [@opensmiles2016]. Our reader does not know them. What should it do when one of them comes?

::: figure fig:gph-refuses {fig=f5-11-signs-it-refuses width=1}
A line with a square bracket, and the answer of the program. The finger stands at the place where the reading stopped.
:::

It must not pass over the sign. If it did, it would read the rest and give you a molecule, only not yours. So it uses the rule of @alg:hlo-error: say what you found, where, and what you expected, and give no result. For `C1CC(C` it says:

```text
C1CC(C cannot be read: position 5: this bracket is never closed
```

There is a second fault in this line, the `1` without a partner. One message is enough for the start. Mend the first fault, and the program tells you the next one. The full program has 16 messages.

::: figure fig:gph-check-line {fig=f5-11-check-line width=1}
For the check: four drawings. One of them belongs to the line in question 1.
:::

::: check chk:from-a-line-to-a-graph
1. Which drawing in @fig:gph-check-line belongs to `CC1CCC(O)C1`?
2. Read `CC(C(C)O)C` with your finger. What lies on the pile when the letter O comes?
3. A friend keeps only *one* waiting atom in place of a pile. A new bracket writes over the old one. For which of these does he get a wrong graph: `CC(C)O`, `CC(C)C(C)C`, `CC(C(C)O)C`?
4. What does the program do with `C12CC1C2`? Which atoms does each digit join?
:::
