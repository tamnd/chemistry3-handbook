---
title: Building stones
---

A language has many thousands of words and only about 26 letters. That is why you can look up a word that you have never seen before. The particles in a bottle of water can be written in the same way. We need five letters for our 15 words.

## Fifteen names {#sec:eqc-fifteen-names}

Look at the names in @fig:eqc-opening again. Some of them are old friends: $\ce{H+}$, $\ce{OH-}$, $\ce{Ca^{2+}}$, $\ce{NH4+}$. Then there is a family around carbon dioxide with $\ce{CO2}$, $\ce{HCO3-}$ and $\ce{CO3^{2-}}$, and a family of four around phosphate. Within a family the members differ only by how many $\ce{H+}$ they carry.

And three names may be new. $\ce{CaHCO3+}$, $\ce{CaCO3}$ and $\ce{CaHPO4}$ are *pairs*. A calcium ion and a negative ion meet in the water and stay together for a while. The $\ce{CaCO3}$ in our list is not chalk. It is one pair, dissolved, with water all around it.

A name in such a list is called a *species*, one kind of particle. In nature the list is much longer. A real well has magnesium, sodium, chloride, sulfate and a hundred other things in it. We took what our question needs, and in @sec:eqc-missing we ask what happens if we forgot something.

## Words from five letters {#sec:eqc-words}

Take $\ce{HCO3-}$. You can think of it as one $\ce{H+}$ and one $\ce{CO3^{2-}}$. And $\ce{CO2}$? In water it is two $\ce{H+}$ and one $\ce{CO3^{2-}}$, less one water:

$$ \ce{2 H+ + CO3^{2-} <=> CO2 + H2O}. $$

There is so much water in water that nobody has to count it. Whatever happens to the few carbonates, there are still about 55 mol of water in a litre. So we leave the water out, and we write $\ce{CO2} = 2\,\ce{H+} + \ce{CO3^{2-}}$.

::: figure fig:eqc-letters {fig=f5-09-letters-and-words width=1}
Five letters and fifteen words. Each species is written with the same five building stones. Water is not counted.
:::

::: definition def:eqc-component (Component) {lean="none: a choice of a language, with nothing to prove"}
A **component** of a solution is one of a few species that you choose so that every species of the solution can be written with them, and each in one way only. In this chapter we also call it a *building stone*. How often the stone $j$ stands in the species $i$ is the number $a_{ij}$. It may be a whole number above zero, zero, or below zero.
:::

The word has a cousin with the same name. In the science of melting and boiling one counts the components of a system too, and means the smallest number of substances from which all its parts can be made. It is the same idea, for other purposes.

## Minus one H⁺ {#sec:eqc-minus-one}

With $\ce{H+}$ as a letter, how do you write $\ce{OH-}$? It has no $\ce{H+}$ to spare. But think of water that has lost one: $\ce{H2O} - \ce{H+}$. The water is not counted, and what stays is $-1$ of $\ce{H+}$.

::: figure fig:eqc-minus-one {fig=f5-09-minus-one-h width=0.95}
The ion OH⁻ is water with one H⁺ taken away. In the table it has a −1 in the column of H⁺.
:::

A letter that is there minus one times is strange in a language. In a table it is only a number. And the charge comes out right by itself: minus one times $+1$ is $-1$. This is a check that works for each row. Multiply each stone with its charge, add up, and you must get the charge of the species. For $\ce{HCO3-}$ it is $1 \times (+1) + 1 \times (-2) = -1$.

::: example ex:eqc-rows (Three rows of the table)
Write $\ce{H2PO4-}$, $\ce{CaHCO3+}$ and $\ce{NH4+}$ with the stones $\ce{H+}$, $\ce{Ca^{2+}}$, $\ce{CO3^{2-}}$, $\ce{PO4^{3-}}$ and $\ce{NH3}$.

- $\ce{H2PO4-}$ has two $\ce{H+}$ and one $\ce{PO4^{3-}}$. The charge is $2 - 3 = -1$. It fits.
- $\ce{CaHCO3+}$ has one $\ce{Ca^{2+}}$, one $\ce{H+}$ and one $\ce{CO3^{2-}}$. The charge is $2 + 1 - 2 = +1$. It fits.
- $\ce{NH4+}$ has one $\ce{NH3}$ and one $\ce{H+}$. The charge is $0 + 1 = +1$. It fits.
:::

::: figure fig:eqc-table {fig=f5-09-table-of-the-bottle width=1}
The whole bottle in one table. In the rows stand the species, in the columns the stones. An empty place is a zero. The last column has the logarithm of the constant, at 25 °C. Data: the tables of the program PHREEQC [@usgswateq4f2026; @parkhurst2013].
:::

## A constant for each word {#sec:eqc-constants}

The last column of @fig:eqc-table is chemistry. It says how gladly the stones come together. Every species has *one* reaction, and it always goes the same way: from the stones to the species. For $\ce{HCO3-}$ the law of mass action (@law:far-mass-action) says

$$ K = \frac{[\ce{HCO3-}]}{[\ce{H+}]\,[\ce{CO3^{2-}}]} = 10^{\qty{10.329}{}}. $$

In other books you find the constant for the way back, $\ce{HCO3- <=> H+ + CO3^{2-}}$, with $\mathrm{p}K_\mathrm{a} = 10.329$. It is the same number. And how do you get the constant of $\ce{CO2}$, which takes two $\ce{H+}$? You go in two steps and add the logarithms.

::: example ex:eqc-two-steps (From two constants to one)
A table says 10.329 for $\ce{H+ + CO3^{2-} <=> HCO3-}$ and 6.352 for $\ce{H+ + HCO3- <=> CO2 + H2O}$. What is the constant for $\ce{2 H+ + CO3^{2-} <=> CO2 + H2O}$?

Reactions that follow one another multiply their constants, so their logarithms add up: $10.329 + 6.352 = 16.681$. This is the number in the row of $\ce{CO2}$.
:::

Now take the logarithm on both sides, for any species. A product becomes a sum, and a power becomes a factor.

::: law law:eqc-mass-action (The amount of a word) {evidence=lab:eqc-phosphate-buffers lean="none: the empirical law of mass action, written with logarithms"}
Let $x_j$ be the logarithm of the amount of the stone $j$, in mol/L. Then the amount $c_i$ of the species $i$ is given by
$$ \lg c_i = \lg K_i + \sum_j a_{ij}\, x_j . $$ {#eq:eqc-mass-action}
It holds at rest and at one temperature. As it stands here it takes amounts for activities, which is good for water with little salt (@sec:eqc-salt).
:::

A stone is a species too. Its row has a single 1, its constant is 1, and $\lg K = 0$.

::: example ex:eqc-one-amount (How much HCO₃⁻?)
Somebody tells you two of the logarithms for our well water: $x = -7.601$ for $\ce{H+}$ and $-5.141$ for $\ce{CO3^{2-}}$. How much $\ce{HCO3-}$ is there?

$\lg c = 10.329 - 7.601 - 5.141 = -2.413$, and $10^{-2.413} = 3.86 \times 10^{-3}$. So it is 3.86 mmol/L. Three numbers were added, and one power of ten was taken. The program does nothing else.
:::

In Go a species has a name, a constant, a charge and its parts:

```go file=examples/F5/bottle/bottle.go region=species
// Parts says how often each building stone stands in a species.
// A number below zero says that something was taken away.
type Parts map[string]int

// A Species is one kind of particle in the water.
type Species struct {
    Name   string
    LogK   float64 // for amounts in mol/L; a building stone has 0
    Charge int
    Parts  Parts
}
```

And the table of the bottle is a slice with fifteen of them. Compare it with @fig:eqc-table, row by row:

```go file=examples/F5/bottle/lists.go region=well
// Well is the list for the water of the well: fifteen species from five stones.
// The constants are for 25 °C. They stand in the file wateq4f.dat of the program PHREEQC,
// and the one of H3PO4 in its file phreeqc.dat.
func Well() []Species {
    return []Species{
        {"H+", 0, 1, Parts{"H+": 1}},
        {"Ca+2", 0, 2, Parts{"Ca+2": 1}},
        {"CO3-2", 0, -2, Parts{"CO3-2": 1}},
        {"PO4-3", 0, -3, Parts{"PO4-3": 1}},
        {"NH3", 0, 0, Parts{"NH3": 1}},
        {"OH-", -14.000, -1, Parts{"H+": -1}},
        {"HCO3-", 10.329, -1, Parts{"H+": 1, "CO3-2": 1}},
        {"CO2", 16.681, 0, Parts{"H+": 2, "CO3-2": 1}},
        {"HPO4-2", 12.346, -2, Parts{"H+": 1, "PO4-3": 1}},
        {"H2PO4-", 19.553, -1, Parts{"H+": 2, "PO4-3": 1}},
        {"H3PO4", 21.721, 0, Parts{"H+": 3, "PO4-3": 1}},
        {"NH4+", 9.252, 1, Parts{"H+": 1, "NH3": 1}},
        {"CaHCO3+", 11.435, 1, Parts{"H+": 1, "Ca+2": 1, "CO3-2": 1}},
        {"CaCO3", 3.224, 0, Parts{"Ca+2": 1, "CO3-2": 1}},
        {"CaHPO4", 15.085, 0, Parts{"H+": 1, "Ca+2": 1, "PO4-3": 1}},
    }
}
```

The names have the form that programs for water use: first the formula, then the charge. The whole program is in the folder `examples/F5/bottle` of the repository of this book. Before it calculates anything, it checks each row in the way of @sec:eqc-minus-one. Give $\ce{HPO4^{2-}}$ the charge $-1$ by mistake, and it stops with this sentence:

```text
row 9, HPO4-2: its charge is -1, and its parts together have -2
```

## Other stones, the same water {#sec:eqc-other-stones}

Who says that $\ce{CO3^{2-}}$ is a stone and $\ce{HCO3-}$ is a word? Only we do. You can take $\ce{HCO3-}$ as the stone. Then $\ce{CO3^{2-}}$ is a word, namely $\ce{HCO3-}$ with $-1$ of $\ce{H+}$. The rows change, and the constants change with them. What does not change is the water. It does not know which letters we use.

::: figure fig:eqc-choose-stones {fig=f5-09-choose-the-stones interactive=choose-the-stones width=1}
A bottle with carbonates, in two sets of stones. The rows and the constants differ, and the five amounts below are the same. In the web edition you choose among four sets.
:::

Two rules hold for the choice. You need as many stones as there are totals. And no stone may be a word made from the others, since then a species could be written in two ways. Both are easy to keep if you take one stone for each family, and $\ce{H+}$.

::: algorithm alg:eqc-table (Write the table of a bottle)
1. List every species that you expect. Leave out the water.
2. Choose a stone for each family, and H⁺.
3. For each species write how often each stone is in it. A stone that was taken away counts below zero.
4. Check the charge of each row.
5. Look up the constant for the way from the stones to the species. Add logarithms if there are two steps.
:::

::: figure fig:eqc-check-stones {fig=f5-09-check-stones width=0.8}
For the check: a table with two rows, one of them empty.
:::

::: check chk:building-stones
1. Fill in the empty row in @fig:eqc-check-stones, and check its charge.
2. Which of these sets can be the stones for a bottle with $\ce{H+}$, $\ce{OH-}$, $\ce{NH3}$ and $\ce{NH4+}$: ($\ce{H+}$, $\ce{NH4+}$), ($\ce{H+}$, $\ce{OH-}$), ($\ce{H+}$, $\ce{NH3}$, $\ce{NH4+}$)?
3. The amounts of $\ce{H+}$ and $\ce{NH3}$ are $10^{-8}$ and $10^{-5}$ mol/L. How much $\ce{NH4+}$ is there? Its constant is $\lg K = 9.252$.
4. Why may we leave out the water, although it takes part in nearly every reaction here?
:::
