---
title: The same molecule twice
---

A colleague sends you a list of substances that he wants to order. One line says `CCO`, and forty lines further down stands `OCC`. The program that writes the order takes both, and two bottles of the same alcohol arrive. For the computer the two texts were different, and that was true. The question was only the wrong one.

## Two orders of one list {#sec:gph-two-orders}

You are free to begin a line where you like, and at each branch you are free to choose the way (@sec:smi-start). So one molecule has many lines. @fig:gph-four-lines has four for ethanol.

::: figure fig:gph-four-lines {fig=f5-11-four-lines-one-molecule width=1}
Four lines for ethanol, with the numbers that each of them gives to the atoms. The molecule is the same, and the lists are not.
:::

Compare the lists of the first two. In `CCO` the oxygen is atom 3. In `OCC` it is atom 1. If you want to show somebody that this is one molecule, you give him a list of partners:

| Atom in `CCO` | its partner in `OCC` |
| -- | -- |
| C 1 | C 3 |
| C 2 | C 2 |
| O 3 | O 1 |

He can check it without trusting you. Each atom has a partner of the same element. Now take each bond of the first list: 1 and 2 are joined, and their partners 3 and 2 are joined, too. 2 and 3 are joined, and so are 2 and 1. No bond is left over on either side. That is a proof. Two molecular graphs are *the same* when there is such a list of partners.

To check the list is easy. But how do you *find* it? One way always works: try them all. For three atoms there are $3 \times 2 \times 1 = 6$ lists. For ten there are 3,628,800, and that takes a computer a moment. Then it goes wrong very fast.

::: figure fig:gph-work-grows {fig=f5-11-work-grows width=0.95}
The number of ways to pair the atoms of two molecules with $n$ atoms each. Each line of the scale on the left is a million million times the line below it.
:::

Cholesterol has 28 atoms. For it there are $3 \times 10^{29}$ lists of partners. A computer that checks a thousand million of them in each second would need about $10^{13}$ years, and the universe has $1.4 \times 10^{10}$ years behind it. So nobody tries them all.

## Numbers that spread {#sec:gph-refine}

Often you do not have to. If a molecule has two atoms with three neighbours and another has only one, they are different, and you need no list of partners for that. So give each atom a number that says something about its place. If the numbers of two molecules do not agree, the molecules differ.

The number of neighbours is a good start, but it is a weak one. Then comes the idea: let each atom ask its neighbours. After one round its number knows something about the neighbours, after two rounds about the neighbours of the neighbours. H. L. Morgan published a method for such numbers in 1965, for the large collection of Chemical Abstracts Service [@morgan1965]. (Of the paper we know the title only. The rules here are our own short form.)

::: algorithm alg:gph-refine (Rounds of numbers)
1. Give each atom the number of its neighbours.
2. Write beside each atom the sum of the numbers of its neighbours. Use only the numbers of the last round, and no new ones.
3. When all atoms have a new number, the round is over. Put the new numbers in the place of the old ones.
4. After each round compare: the symbols with their numbers, sorted, for both molecules. If the two lists differ, the molecules are different.
5. If they agree, go back to rule 2, or stop and say "no difference found".
:::

::: figure fig:gph-numbers-spread {fig=f5-11-numbers-that-spread width=1 interactive=numbers-that-spread}
2-Methylbutane at the start and after one, two and three rounds. Atoms 1 and 3 have the same number in every round.
:::

Do the first round of @fig:gph-numbers-spread by hand. Atom 2 has the neighbours 1, 3 and 4 with the numbers 1, 1 and 2, so its new number is 4. Atom 5 has one neighbour, atom 4, with the number 2. So it gets a 2. At the start atoms 1 and 5 were both 1. Now one has 3 and the other 2: they are parted. Atom 5 hangs on a carbon with two neighbours, and atom 1 on a carbon with three.

Look at atoms 2 and 4, too. They began with 3 and 2, and after the first round both have 4. So a difference can go away again, because sums can be equal by chance. That does no harm if you compare after *each* round. What was different once is different.

::: example ex:gph-refine (Five methyl groups)
Cholesterol has five methyl groups: atoms 1, 3 and 8 on the chain, and atoms 27 and 28 on the rings. Each of them has one neighbour, so all five begin with the number 1. Can the numbers tell them apart?

| Round | atom 1 | atom 3 | atom 8 | atom 27 | atom 28 |
| -- | -- | -- | -- | -- | -- |
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 3 | 3 | 3 | 4 | 4 |
| 2 | 4 | 4 | 6 | 9 | 9 |
| 3 | 11 | 11 | 17 | 27 | 28 |

*Round 1.* The two on the rings hang on carbons with four neighbours, and the three on the chain on carbons with three. One round parts them.

*Round 2.* Atom 8 leaves its group. Its neighbour, atom 7, stands beside a ring, and that makes the numbers larger there.

*Round 3.* The two on the rings part.

*And atoms 1 and 3?* They have the same number in each round, for ever. They are the two methyl groups at the end of the chain, and if you exchange them, you get the same graph. No rule that looks at neighbours can part what is alike.
:::

## The rounds in Go {#sec:gph-rounds-in-go}

`First` and `Round` are the first two rules. The new numbers go into a slice of their own, `sums`, so that no atom sees a new number too early.

```go file=examples/F5/graph/same.go region=degree
// First gives each atom the number of its neighbours.
func First(m Molecule) []int {
    numbers := []int{}
    for _, list := range Neighbours(m) {
        numbers = append(numbers, len(list))
    }
    return numbers
}

// Round gives each atom a new number: the sum of the numbers of its neighbours.
func Round(m Molecule, numbers []int) []int {
    sums := make([]int, len(numbers))
    for i, list := range Neighbours(m) {
        for _, j := range list {
            sums[i] = sums[i] + numbers[j]
        }
    }
    return sums
}
```

```text
go run ./F5/cmd/11-numbers

ethanol CCO
  round 0 [1 2 1]
  round 1 [2 2 2]
  round 2 [2 4 2]
dimethyl ether COC
  round 0 [1 2 1]
  round 1 [2 2 2]
  round 2 [2 4 2]
2-methylbutane CC(C)CC
  round 0 [1 3 1 2 1]
  round 1 [3 4 3 4 2]
  round 2 [4 10 4 6 4]
  round 3 [10 14 10 14 6]
cholesterol CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C
  round 0 [1 3 1 2 2 2 3 1 3 2 2 3 4 2 2 3 3 2 2 3 4 2 2 3 2 1 1 1]
  round 1 [3 4 3 5 4 5 6 3 9 5 5 9 9 6 5 9 8 5 5 8 9 6 5 5 6 3 4 4]
  round 2 [4 11 4 8 10 10 17 6 20 14 14 22 28 14 15 22 23 13 13 20 27 14 11 14 13 5 9 9]
  round 3 [11 16 11 21 18 27 36 17 59 34 36 65 65 43 36 65 57 36 33 53 65 38 28 29 34 14 27 28]
```

The first numbers of ethanol and of dimethyl ether are the same, 1, 2, 1. So numbers alone are not enough, and rule 4 says: compare them *with the symbols*. `Labels` writes `C1`, `C2`, `O1` for ethanol, and `C1`, `C1`, `O2` for the ether. `slices.Sort` puts texts in the order of the alphabet, and so the order of the atoms in the line plays no part any more.

```go file=examples/F5/graph/same.go region=differ
// Labels writes the letter of each atom with its number, and sorts them.
func Labels(m Molecule, numbers []int) []string {
    labels := []string{}
    for i, atom := range m.Atoms {
        labels = append(labels, fmt.Sprint(atom.Name, numbers[i]))
    }
    slices.Sort(labels)
    return labels
}

// Differ says true when the labels of a round do not agree: these are two molecules.
// False says only that so many rounds did not find a difference.
func Differ(a, b Molecule, rounds int) bool {
    x, y := First(a), First(b)
    for n := 0; n < rounds; n++ {
        if !slices.Equal(Labels(a, x), Labels(b, y)) {
            return true
        }
        x, y = Round(a, x), Round(b, y)
    }
    return !slices.Equal(Labels(a, x), Labels(b, y))
}
```

```text
do these two differ after ten rounds?
CCO COC true
CCO OCC false
C1CCC2CCCCC2C1 C1CCCC1C1CCCC1 false
```

**Break it.** Write the new number into the old slice at once. Then atom 2 already uses the new number of atom 1. The numbers now depend on the order of the atoms in the line, and `CCO` and `OCC` get different ones. The program says "different" for one molecule. The two bottles from the start arrive again.

## "No difference found" {#sec:gph-no-difference}

`true` is a proof: there is a difference, and you can point to it. `false` is much weaker. It says that ten rounds have found nothing. Look at the last pair of the output. Both lines have ten atoms and eleven bonds. Both are $\ce{C10H18}$. In both, two atoms have three neighbours and eight have two. The rounds never find a difference, and yet these are two molecules.

::: figure fig:gph-same-numbers {fig=f5-11-same-numbers-other-molecule width=1}
Two molecules with the same numbers in every round. On the left all eleven bonds are in rings, and on the right only ten.
:::

On the left two rings of six share a side. On the right two rings of five are joined by a bond. A person sees it at once, and `InRing` sees it, too: 11 bonds in rings against 10. But for the rounds each atom has the same kind of neighbours, with the same kind of neighbours behind them, and so on without end.

The rounds are blind for one more thing. They do not look at the order of a bond. Ethanal, `CC=O`, has the same labels as ethanol, and only the hydrogens tell them apart. So compare the formulas first.

::: figure fig:gph-same-formula {fig=f5-11-same-formula-other-graph width=1}
Ethanol and dimethyl ether. The formula finds no difference, the numbers find none, and the symbols with their numbers do.
:::

To prove that two graphs are the same, you still need the list of partners. But now the search is short. An atom with the label `C4` can only go to an atom with `C4`. For most molecules a few tries are left. A full program goes further. It uses the numbers to choose one line among all the possible ones, always the same for the same molecule. This is the canonical line (@sec:smi-many), and Volume F9 builds it. Then two molecules are the same when two texts are the same, and the colleague gets one bottle.

::: misconception mis:gph-one-line (Another line, another molecule?)
*The idea:* `CCO` and `OCC` are different texts, so a database has two substances.

*What is true:* a line is one way to walk through a graph, and there are many ways. @mis:smi-one-line has the same trap for a person who marks homework. For a program it is worse, since a program compares texts so easily. Before you compare two lines, turn both into graphs, or give both to one program that writes the canonical line. We found no study that counts how often this idea is met.
:::

::: figure fig:gph-one-line {fig=f5-11-error-one-line-one-molecule width=0.95}
Two texts that differ, and one graph. The comparison belongs behind the reading and not before it.
:::

::: figure fig:gph-check-same {fig=f5-11-check-same width=0.95}
For the check: three pairs of drawings. Which pairs show one molecule?
:::

::: check chk:the-same-molecule-twice
1. For each pair in @fig:gph-check-same: the same molecule or not? Give the partners, or name one difference.
2. Do two rounds of @alg:gph-refine for propan-2-ol, `CC(C)O`. Which atoms get the same number? Do they have the same label?
3. A program says after five rounds "no difference found". What may you write in your report?
4. How many lists of partners are there for two molecules with five atoms each?
:::
