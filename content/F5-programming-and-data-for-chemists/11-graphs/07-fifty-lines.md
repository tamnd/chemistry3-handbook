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
// one prints a row: the two formulas, the rings and the mass.
func one(name, record, line string) {
    m, err := graph.Read(line)
    if err != nil {
        fmt.Println(name+":", err)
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
    row := "%-24s %-12s %-12s %d %8.3f\n"
    fmt.Printf(row, name, record, ours, graph.Rings(m), mass)
}
```

**Do it.** With a computer, run `go run ./F5/cmd/11-fifty` from the folder `examples`. Without one, use the output here.

```text
water                    H2O          H2O          0   18.015
carbon-dioxide           CO2          CO2          0   44.009
methane                  CH4          CH4          0   16.043
propane                  C3H8         C3H8         0   44.097
butane                   C4H10        C4H10        0   58.124
ethanol                  C2H6O        C2H6O        0   46.069
glycerol                 C3H8O3       C3H8O3       0   92.094
propane-1-2-diol         C3H8O2       C3H8O2       0   76.095
acetone                  C3H6O        C3H6O        0   58.080
acetic-acid              C2H4O2       C2H4O2       0   60.052
lactic-acid              C3H6O3       C3H6O3       0   90.078
malic-acid               C4H6O5       C4H6O5       0  134.087
citric-acid              C6H8O7       C6H8O7       0  192.123
ethanedioic-acid         C2H2O4       C2H2O4       0   90.034
benzoic-acid             C7H6O2       C7H6O2       1  122.123
salicylic-acid           C7H6O3       C7H6O3       1  138.122
stearic-acid             C18H36O2     C18H36O2     0  284.484
hexadecan-1-ol           C16H34O      C16H34O      0  242.447
tristearin               C57H110O6    C57H110O6    0  891.501
urea                     CH4N2O       CH4N2O       0   60.056
glycine                  C2H5NO2      C2H5NO2      0   75.067
cysteine                 C3H7NO2S     C3H7NO2S     0  121.154
edta                     C10H16N2O8   C10H16N2O8   0  292.244
nicotinic-acid           C6H5NO2      C6H5NO2      1  123.111
caffeine                 C8H10N4O2    C8H10N4O2    2  194.194
paracetamol              C8H9NO2      C8H9NO2      1  151.165
aspirin                  C9H8O4       C9H8O4       1  180.159
ibuprofen                C13H18O2     C12H16O2     1  192.258
diclofenac               C14H11Cl2NO2 C14H11Cl2NO2 2  296.147
vanillin                 C8H8O3       C8H8O3       1  152.149
maltol                   C6H6O3       C6H6O3       1  126.111
benzaldehyde             C7H6O        C7H6O        1  106.124
eugenol                  C10H12O2     C10H12O2     1  164.204
thymol                   C10H14O      C10H14O      1  150.221
menthol                  C10H20O      C10H20O      1  156.269
camphor                  C10H16O      C10H16O      2  152.237
limonene                 C10H16       C10H16       1  136.238
carvone: position 3: the ring number 1 waits here for a second 1, and none comes
eucalyptol               C10H18O      C10H18O      2  154.253
2-phenylethanol          C8H10O       C8H10O       1  122.167
methyl-salicylate        C8H8O3       C8H8O3       1  152.149
3-methylbutyl-ethanoate  C7H14O2      C7H14O2      0  130.187
ethyl-butanoate          C6H12O2      C6H12O2      0  116.160
ethyl-acetate            C4H8O2       C4H8O2       0   88.106
2-phenoxyethan-1-ol      C8H10O2      C8H10O2      1  138.166
methylparaben            C8H8O3       C8H8O3       1  152.149
bht                      C15H24O      C15H24O      1  220.356
avobenzone               C20H22O3     C20H22O3     2  310.393
octocrylene              C24H27NO2    C24H27NO2    2  361.485
tocopheryl-acetate       C31H52O3     C31H52O3     2  472.754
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

The two faults were found by different means. The first one broke a rule of the language, and the reader found it without help. The second one broke no rule. The line is a good line, and it belongs to a real molecule. Only the second witness, the formula in the record, gave it away.

**And the 48 others?** They are not proved. Thymol from thyme has the formula $\ce{C10H14O}$, and its line is `Cc1ccc(C(C)C)c(O)c1`. If somebody hangs the oxygen beside the methyl group and not beside the branch of three carbons, the formula is the same, the number of rings is the same, and the mass is the same. The substance is carvacrol [@wikipediathymol2026]. A comparison of formulas finds a wrong count. It never finds a wrong neighbour. For that you need a third witness, such as a second line from another source and the numbers of @alg:gph-refine.
