---
title: Hunt eight mistakes
---

Now it is your turn. The eight copies from the beginning of the chapter are in the repository, with the letters a to h. You know the eight mistakes, but not which letter has which.

## The hunt {#sec:tst-hunt}

**Not yet tested by a person.** A program has done the steps on the computer, line by line, and the table at the end is what was printed. No person has played the hunt for us yet, neither with a computer nor on paper.

**The question.** How many tests do you need until all eight lamps are red and the right parser is still green?

Write down your guess before you begin: ______ tests.

:::: lab lab:tst-hunt-eight-bugs (Eight copies, eight mistakes) {kind=data data="examples/F5/hunt, made for this book"}

The data are eight programs, and you are looking for what is wrong with them. There are two ways to do it.

**With a computer.** The tests are two lists in the file `examples/F5/hunt/hunt.go`:

```go file=examples/F5/hunt/hunt.go region=lists
// Case is one test: a formula, and its atoms as a person counted them.
type Case struct {
    Text string
    Want map[string]int
}

// Good has the formulas that each copy must read. Write your own below the first one.
var Good = []Case{
    {"H2O", map[string]int{"H": 2, "O": 1}},
}

// Bad has the texts that each copy must refuse.
var Bad = []string{}
```

1. Do not open the folders `a` to `h`. That would spoil the game.
2. Choose a formula with @alg:tst-choose. Count its atoms with a pencil.
3. Write it as a new line into the list `Good`. A text that must be refused goes into `Bad`, between the curly brackets and with quotation marks.
4. Run the program from the folder `examples`: `go run ./F5/cmd/02-hunt`.
5. Fill in one line of your table. Read what the red lamps say, and guess which mistake each copy has.
6. Go on until each of the eight is red. If the copy called `right` turns red, count your atoms again.

**On paper, with a friend.** Your friend is the copy. In secret he or she picks one of the eight mistakes in @sec:tst-table and writes its number on a slip of paper. You name a formula, or a text that is none. Your friend answers with the list of atoms, or with "error", as this copy would. You find out the number with as few questions as you can. Then you change places.

::::

::: figure fig:tst-lab-table {fig=f5-02-lab-hunt-table width=1}
A table for the hunt, with the first line filled in. Copy it, and leave room for ten tests.
:::

This is the first red lamp of somebody who began with table salt:

::: figure fig:tst-lab-red {fig=f5-02-lab-one-red-lamp width=1}
The answer of the program after the line for `NaCl` was added. All other copies are still green.
:::

Read such a line slowly. Sodium chloride has become carbon and nitrogen, and the mass is that of a CN group. Which rule makes C out of Cl and N out of Na?

**What you should find.** With the nine inputs of @fig:tst-against you need six. Here is who is who:

| Copy | Its mistake | A short test that shows it | What it says |
| -- | ---------------- | ---------- | ---------------- |
| a | 5, the second time wins | `CH3COOH` | C 1, H 1, O 1 |
| b | 7, skips what it does not know | `Water` | an empty list, 0.000 g/mol |
| c | 3, no number behind a bracket | `Ca(OH)2` | Ca 1, O 1, H 1 |
| d | 1, the first letter only | `NaCl` | N 1, C 1 |
| e | 8, the open bracket | `Ca(OH2` | Ca 1, 40.078 g/mol |
| f | 6, no number for the water | `CuSO4·5H2O` | Cu 1, S 1, O 5, H 2 |
| g | 2, the last digit only | `C12H22O11` | C 2, H 2, O 1 |
| h | 4, the last atom only | `Ca(OH)2` | Ca 1, O 1, H 2 |

On paper there is a trick. One long formula can show several mistakes at once, and each of them gives another list. Have a look at @exr:tst-smallest-set after you have played.

**It did not work?** If a copy stays green after ten tests, look at what your tests have in common. Is there a text among them that must be refused? If the program does not start at all, read the message of the compiler. Its first line only names the folder. The second names the file and the line, and it says something like `possibly missing comma`. Then look at the end of your new line.

**Change one thing.** There is a ninth folder, `mine`. The parser in it is right. Put a mistake of your own into it, one sign only, and let a friend hunt for it. A good one is hard to find and easy to explain. When you have found out what your friend needed, put the test into your own list. (Is it hard to think of one? Have a look at the list of 24 changes in `examples/F5/cmd/02-plant/main.go`.)

## What the hunt teaches {#sec:tst-hunt-teaches}

You have done something here that is rare. You knew that there *were* eight mistakes. With your own program you do not know this. You see green lamps, you feel good, and nobody tells you to go on.

So take the last number with you: how many tests did you write before you had the first red lamp? That is how long a wrong program would have looked right to you.
