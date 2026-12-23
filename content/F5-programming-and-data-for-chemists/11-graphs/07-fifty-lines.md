---
title: Fifty lines and two faults
---

Fifty substances from kitchens, bathrooms and medicine cabinets stand in one file. Each has a name, a formula and a line of SMILES. Someone made two mistakes in the lines. You will find them with a method that needs no drawing: ask two sources the same question, and look where they disagree.

## Two witnesses for one molecule {#sec:gph-fifty}

:::: lab lab:gph-fifty-lines (Fifty lines and two faults) {kind=data data="examples/F5/data/11-fifty-lines.txt, made for this book"}

**The question.** In which two lines is the fault, and what kind of fault is it?

**What you have.** The file `examples/F5/data/11-fifty-lines.txt` with 50 rows. The names, the formulas and the lines come from the records of substances of this project. Two of the lines were changed by hand for this lab. Each row looks like this:

```text
ethanol C2H6O CCO
```

**What the program does.** It reads the line and computes the formula with the functions of this chapter. Then it takes the molar mass from the parser of Chapter 1. It prints the formula of the record, its own formula, the number of rings and the mass in g/mol. It does *not* say whether the two formulas agree. That is your work.

```go file=examples/F5/cmd/11-fifty/main.go region=one
// one prints a row of the lab: the formula of the record, our formula, the rings and the mass.
func one(name, record, line string) {
    m, err := graph.Read(line)
    if err != nil {
        fmt.Println(name, "cannot be read:", err)
        return
    }
    ours := graph.Formula(m)
    atoms, err := formula.Parse(ours)
    if err != nil {
        fmt.Println(name, "has a formula that cannot be read:", err)
        return
    }
    mass, err := formula.Mass(atoms)
    if err != nil {
        fmt.Println(name, "cannot be weighed:", err)
        return
    }
    fmt.Printf("%-24s %-10s %-10s %d %8.3f\n", name, record, ours, graph.Rings(m), mass)
}
```

**Do it.** With a computer, run `go run ./F5/cmd/11-fifty` from the folder `examples`. Without one, use the output here.

```text
FIFTYOUT
```

1. Go down the list with a ruler and compare the two formulas. Mark the row in which they differ, and the row that cannot be read.
2. For the row that cannot be read, write the line on paper and go through it with the finger. Which digit has no partner? Where should the partner stand, so that the formula of the record comes out?
3. For the row with two formulas, write down the difference atom by atom. Which piece is missing?
4. Take five rows with rings and count them in the line, by pairs of digits. Do you agree with the program?

| | Row | What is wrong | The line as it should be |
| -- | ---------- | ---------------- | ---------------- |
| first fault | | | |
| second fault | | | |

**What a fault may still hide.** Forty-eight rows have two equal formulas. Does this prove that the 48 lines are right? Write down your answer, and one example, before you read on.

::::

**What you should find.** The line of carvone cannot be read. A `1` stands at position 3 and waits for a partner that never comes. The line of ibuprofen gives $\ce{C12H16O2}$, and the record says $\ce{C13H18O2}$. The difference is $\ce{CH2}$: one letter `C` is missing, and the hydrogens followed without a word. @exr:gph-two-faults asks for the repair.

The two faults were found by different means. The first one broke a rule of the language, and the reader found it alone. The second one broke no rule. The line is a good line, and it belongs to a real molecule. Only the second witness, the formula in the record, gave it away.

**And the 48 others?** They are not proved. Thymol from thyme has the formula $\ce{C10H14O}$, and its line is `Cc1ccc(C(C)C)c(O)c1`. If somebody hangs the oxygen beside the methyl group and not beside the branch of three carbons, the formula is the same, the number of rings is the same, and the mass is the same. The substance is carvacrol [@wikipediathymol2026]. A comparison of formulas finds a wrong count. It never finds a wrong neighbour. For that you need a third witness, such as a second line from another source and the numbers of @alg:gph-refine.
