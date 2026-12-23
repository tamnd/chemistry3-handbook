---
title: Bonds minus atoms
---

Look at naphthalene. You see two rings, and you see them at once. You cannot say how you did it. Now shut your eyes, and let somebody read you the table: "Atom 1 is joined to 2 and to 10. Atom 2 is joined to 1 and to 3." After three rows you have lost your way. This is the place of the program. It must find the rings without seeing them.

## A walk over all atoms {#sec:gph-walk}

Think of the molecule as a house. The atoms are rooms, and the bonds are doors. You stand in one room in the dark with a piece of chalk, and you want to visit every room. In each new room you make a mark on the floor. Then you try the doors, one after the other. If there is a mark behind the door already, you do not go in. If all doors are used up, you go back through the door by which you came.

::: algorithm alg:gph-walk (A walk over all atoms)
1. Mark this atom.
2. Take its neighbours one after the other from the table.
3. If a neighbour has no mark, go to it and begin there with rule 1. When you come back, go on with the next neighbour.
4. When no neighbour is left, go back to the atom from which you came.
:::

@fig:gph-walk has the walk through naphthalene. The bonds that you went through are blue. How many are there? Each atom has a mark, and each was entered for the first time by exactly one bond. Only the first atom was not entered, because you began there. So there are ten atoms and nine blue bonds.

::: figure fig:gph-walk {fig=f5-11-walk-over-all-atoms width=1}
A walk through naphthalene from atom 1. The nine blue bonds led to a new atom. The two orange ones, broken, would lead to an atom that has a mark.
:::

Naphthalene has eleven bonds. Two were not used. What is special about them? Take the first orange bond. Its two ends are both in the blue part, so you can already go from the one to the other on blue bonds. The orange bond gives you a *second* way. Two different ways between the same two atoms make a ring.

So each bond that is left over closes one ring. Bonds minus blue bonds is $11 - 9 = 2$, and the number of blue bonds is always one less than the number of atoms.

## A function that calls itself {#sec:gph-recursion}

Rule 3 is strange. It says: go to the neighbour and begin with rule 1. The rules use themselves. A function can do the same, and this is called *recursion*: inside `walk` stands a call of `walk`. The call that is not finished waits until the new one is over, like a sheet on a pile, and Go keeps this pile for you.

```go file=examples/F5/graph/rings.go region=walk
// walk marks this atom, and then goes to each neighbour that has no mark yet.
func walk(near [][]int, atom int, seen []bool) {
    seen[atom] = true
    for _, next := range near[atom] {
        if !seen[next] {
            walk(near, next, seen)
        }
    }
}
```

`seen` has one box for each atom, and `true` is the chalk mark. Follow it with ethanol. `walk` at atom 1 marks it and finds atom 2 without a mark. So `walk` begins at atom 2, marks it, and skips atom 1, because it has a mark. It goes to atom 3, marks it and finds nothing new. Then the three calls end, the last one first.

Will it always come to an end? Yes. Each call marks an atom that had no mark, and there are only so many atoms. If you leave out the line `seen[atom] = true`, the program walks from atom 1 to atom 2 and back to atom 1, on and on, until the memory for the pile is full and Go stops it.

The second function counts the pieces:

```go file=examples/F5/graph/rings.go region=pieces
// Pieces counts how often a walk must start until each atom has a mark.
func Pieces(m Molecule) int {
    near := Neighbours(m)
    seen := make([]bool, len(m.Atoms))
    pieces := 0
    for atom := range m.Atoms {
        if !seen[atom] {
            pieces++
            walk(near, atom, seen)
        }
    }
    return pieces
}
```

`Pieces` begins a walk, looks for an atom without a mark, and begins again there. It counts how often it had to begin. For one molecule that is one time. For a line with a dot it is more.

## Take the bonds away {#sec:gph-take-away}

The walk began at atom 1 and took the neighbours in one order. With another order other bonds are left over. Is their number still the same? To be sure we need an argument that does not depend on the walk. Here is the one from the question at the start: take bonds away.

::: figure fig:gph-take-away {fig=f5-11-take-bonds-away width=1 interactive=take-bonds-away}
Naphthalene, and what is left when two bonds are gone. Nothing fell off, and now each bond is needed. On the site you choose the bonds.
:::

We need a word for this number. The **ring count** of a molecule is the number of bonds that you can take away, one after the other, without a new piece, until no ring is left.

::: theorem thm:gph-ring-count (Bonds minus atoms) {lean="none: proved in the text by taking bonds away"}
A molecule has $V$ atoms and $E$ bonds between them, and it is in $P$ pieces. Then its ring count is
$$ R = E - V + P, $$ {#eq:gph-ring-count}
whichever bonds you take away, and in whichever order.
:::

::: proof
1. *A bond in a ring can go.* Take away a bond of a ring. Its two atoms are still held together the other way round the ring. So no new piece appears. One bond is gone, and the number of atoms is the same.
2. *Do this until no ring is left.* Call the number of bonds that you took $R$. Now $E - R$ bonds are left, and still $P$ pieces.
3. *Now each bond is needed.* Take any of the bonds that are left, between atoms $a$ and $b$. If $a$ and $b$ were still joined without it, there would be a second way from $a$ to $b$, and this way with the bond would be a ring. But there is no ring. So the piece falls into exactly two: what is joined to $a$, and what is joined to $b$.
4. *Take them all away.* At the start there are $P$ pieces, and each bond adds exactly one. At the end no atom has a partner, and that makes $V$ pieces. So $V - P$ bonds were left.
5. *Put 2 and 4 together.* $E - R = V - P$, and so $R = E - V + P$.

No step asked which ring you opened first. The right side has only the numbers of the molecule from the start.
:::

Try it with the question from the start of the chapter. Naphthalene has $11 - 10 + 1 = 2$. You can erase two bonds and not a third one, in whatever order you go. The letters $V$ and $E$ come from mathematics, where a point is called a vertex and a line an edge.

::: figure fig:gph-subtraction {fig=f5-11-one-subtraction width=0.95}
Atoms without hydrogen, bonds and rings of nine molecules. Each is one piece, so the last column is bonds minus atoms, plus 1.
:::

::: example ex:gph-rings (Rings from a line, without a drawing)
*Cholesterol.* The line has 28 letters, so $V = 28$. Each letter after the first gives a bond, and that makes 27. The digits stand in four pairs, and each pair gives one more. So $E = 31$ and $R = 31 - 28 + 1 = 4$. These are the two numbers from the first page.

*Menthol.* 11 letters, 10 bonds from them and one from the pair of ones: $R = 11 - 11 + 1 = 1$.

*Vitamin C*, `C(C(C1C(=C(C(=O)O1)O)O)O)O`. There are 12 letters and one pair of digits: 12 atoms, 12 bonds, one ring.

*Table sugar*, `OCC1OC(CO)(OC2OC(CO)C(O)C(O)C2O)C(O)C1O`. There are 23 letters and two pairs of digits: 23 atoms, 24 bonds, two rings.
:::

You may have noticed it: in a line of SMILES the ring count is the number of pairs of digits. The one who wrote the line has opened each ring once, as you did with the eraser. Then why subtract at all? Because most molecules do not come as a line. In many files there is only the list of bonds, with no digits. The subtraction works for every list.

In Go it is one line. The second function asks the same question for one bond at a time.

```go file=examples/F5/graph/rings.go region=rings
// Rings counts the bonds that are left over when each piece is held together.
func Rings(m Molecule) int {
    return len(m.Bonds) - len(m.Atoms) + Pieces(m)
}

// InRing says for each bond whether it is in a ring: without it no new piece appears.
func InRing(m Molecule) []bool {
    in := make([]bool, len(m.Bonds))
    for i := range m.Bonds {
        less := Molecule{Atoms: m.Atoms}
        less.Bonds = append(less.Bonds, m.Bonds[:i]...)
        less.Bonds = append(less.Bonds, m.Bonds[i+1:]...)
        in[i] = Pieces(less) == Pieces(m)
    }
    return in
}
```

## Two pieces {#sec:gph-two-pieces}

What is the $P$ good for, if it is always 1? It is not always 1. Sodium benzoate is a salt that keeps drinks fresh. Its graph has a sodium ion that is joined to nothing, and a benzoate ion. There are 10 atoms and 9 bonds.

::: figure fig:gph-two-pieces {fig=f5-11-two-pieces width=0.85}
Sodium benzoate as a graph. Ten atoms and nine bonds, but one ring, because the graph has two pieces.
:::

Forget the pieces, and always add 1. Then you get $9 - 10 + 1 = 0$, no ring. The number looks fine, and nothing warns you. With $P = 2$ it is $9 - 10 + 2 = 1$, and that is the ring that you see. So the program counts the pieces with a walk and does not take them for granted.

## Which bonds are in a ring? {#sec:gph-which-bonds}

Four rings in cholesterol, but where? The number 4 does not say it. A chemist wants to know it for each bond, because a chain can turn about a single bond and a ring cannot (@sec:ske-rings).

The proof has the answer in it. If a bond can go and no new piece appears, it is in a ring. If the molecule falls apart, it is a bond of a chain. The function `InRing` does just this. It makes a second molecule without the bond, counts the pieces of both, and compares.

::: figure fig:gph-ring-or-chain {fig=f5-11-ring-or-chain-bond width=1}
One bond of menthol is taken away, first one of the ring and then one of the chain. Count the pieces.
:::

```text
go run ./F5/cmd/11-rings
```

```text
ethanol      C2H6O       3 atoms  2 bonds 0 rings  0 bonds in rings
benzene      C6H6        6 atoms  6 bonds 1 rings  6 bonds in rings
menthol      C10H20O    11 atoms 11 bonds 1 rings  6 bonds in rings
vitamin C    C6H8O6     12 atoms 12 bonds 1 rings  5 bonds in rings
naphthalene  C10H8      10 atoms 11 bonds 2 rings 11 bonds in rings
caffeine     C8H10N4O2  14 atoms 15 bonds 2 rings 10 bonds in rings
sucrose      C12H22O11  23 atoms 24 bonds 2 rings 11 bonds in rings
adamantane   C10H16     10 atoms 12 bonds 3 rings 12 bonds in rings
cholesterol  C27H46O    28 atoms 31 bonds 4 rings 20 bonds in rings
```

In cholesterol 20 of the 31 bonds are in rings. In naphthalene and in adamantane it is all of them.

**Break it.** Somebody has a shorter rule for ring bonds: "a bond is in a ring when both of its atoms are ring atoms". For menthol, naphthalene and cholesterol it gives the same answer. Two rings that are joined by one single bond show the mistake, as in biphenyl, `c1ccccc1c1ccccc1`. Both ends of the bond in the middle are ring atoms, and still the bond is in no ring. Cut it, and you hold two pieces.

## How many rings does the eye see? {#sec:gph-eye}

The subtraction says 2 for naphthalene. A child who looks at the drawing may say 3, because the outer edge is a ring of ten, too. Is the child wrong?

::: figure fig:gph-three-rings {fig=f5-11-three-rings-in-the-eye width=1}
Three closed ways in naphthalene. The large one is made of the two small ones without their common side.
:::

No. There are three closed ways along the bonds. But the third is made of the first two: put them together, leave out the side that they share, and you have the outer edge. The ring count tells how many you need to make all the others. It is the number of bonds that you must cut, and not the number of round shapes that you can find.

With a molecule in space the eye has more trouble. In @fig:gph-cage are ten carbon atoms in a cage. This is adamantane, and each of its four faces is a ring of six.

::: figure fig:gph-cage {fig=f5-11-cage-counts-three width=0.95}
Adamantane without its hydrogens. The eye finds four rings of six. The subtraction says $12 - 10 + 1 = 3$.
:::

So three, although you can point to four. Cut a bond in each of three rings, and the fourth is open as well. It has no bond for itself, since each of its bonds also belongs to one of the others. Chemists write *tricyclo* in the name of such a cage, three rings, and they mean this number.

For cholesterol the eye and the subtraction agree. Its four rings lie side by side, and nothing is closed behind your back. @fig:gph-turn shows them in space, where they are not flat at all.

::: figure fig:gph-turn {fig=f5-11-turn-cholesterol width=1 interactive=turn-cholesterol}
The rings of cholesterol from the side of the ring plane. The bonds in rings are blue. On the site you turn the molecule. The subtraction gives 4 from every side.
:::

::: misconception mis:gph-program-sees (Does the program see the ring?)
*The idea:* the program looks at the drawing on the screen and sees a ring in it, as I do.

*What is true:* the drawing is made last. First there are two lists, and the ring count comes from them (@thm:gph-ring-count). You can test the idea with the subtraction of @sec:gph-take-away. Pull an atom of a ring to the other end of the screen, so that nobody would call it a ring any more. The program still says 1. Or draw a chain whose two ends lie on top of each other, with no bond between them. It looks closed, and the program says 0. We looked for a study that counts how many learners think so, and found none.
:::

::: figure fig:gph-program-sees {fig=f5-11-error-program-sees-shape width=1}
A ring that looks open and a chain that looks closed. The program is right both times, because it reads the lists.
:::

::: figure fig:gph-check-rings {fig=f5-11-check-rings width=0.95}
For the check: three graphs without letters. Count the points and the lines before you look for rings.
:::

::: check chk:bonds-minus-atoms
1. How many rings do the three graphs in @fig:gph-check-rings have? Two of the graphs are drawn with crossing lines.
2. A molecule has 17 atoms besides hydrogen and 19 bonds, in one piece. How many rings?
3. A program says $R = -1$. What went wrong?
4. How many bonds does the walk use in a molecule with 23 atoms and two rings? How many are left over?
:::
