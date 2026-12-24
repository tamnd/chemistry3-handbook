---
title: One crystal from far away
---

Now the program goes out into the street, for one question. We could ask for anything. We ask for ice, because then we can check the answer with something that you know from the kitchen: ice floats.

## The first real question {#sec:dbs-cod}

The Crystallography Open Database collects crystals: the size of the unit cell, and where the atoms sit. It began in 2003, and it is made by people who study crystals, for everybody [@grazulis2012]. When we looked in December 2026, it had 535,110 entries [@cod2026]. Most of them come from a paper in which somebody reports a measurement.

Before the program may go, we do by hand what @alg:dbs-ask says. The place has no page of rules: the address `/robots.txt` gives a 404. The first page says that the data are free for every use. So one slow question is welcome. Look yourself on the day you try it, because all this can change.

One thing we could not read. The same people have a wiki with more advice, and our computer did not trust its certificate. A certificate is the identity card of a place, and here something was wrong with it. There is a switch in every such program that says "go on, I do not care". We did not use it, and we did not read the wiki. A closed door is a closed door, also when it is probably only a rusty lock.

```go file=examples/F5/cmd/12-ice/main.go region=ice
file, err := a.Get("https://www.crystallography.net/cod/1538173.cif")
if err != nil {
    fmt.Println(err)
    return
}
volume, err1 := ask.Field(string(file), "_cell_volume")
units, err2 := ask.Field(string(file), "_cell_formula_units_Z")
if err1 != nil || err2 != nil {
    fmt.Println(err1, err2)
    return
}
fmt.Println("volume", volume, "Å³, units", units)
fmt.Printf("density %.3f g/cm³\n", ask.Density(units, 18.015, volume))
```

The program asks for the file, takes two numbers out of it, and prints the density. We ran it on 24 December 2026.

```text
volume 129.171 Å³, units 4
density 0.926 g/cm³
2 questions went out
```

Two questions went out: one for the page of rules, and one for the record. We started it a second time. Now the answer came from the store, and the last line was `0 questions went out`.

The file is a plain text with 83 lines. @fig:dbs-cif shows some of them.

::: figure fig:dbs-cif {fig=f5-12-lines-of-a-crystal-file width=1}
Six lines from the file of entry 1538173. Each has a name and a value, and no unit. The units stand in the rules of the format: ångström, degrees, cubic ångström. Data: Goto, Hondoh and Mae [@goto1990].
:::

The line that ends with `_Z` says how many units of the formula are in one cell. For ice it is 4 molecules. The function `Field` goes through the lines and takes the one with the right name.

```go file=examples/F5/ask/record.go region=cell
// Field gives the number that stands behind a name in a crystal file.
func Field(file, name string) (float64, error) {
    for _, line := range strings.Split(file, "\n") {
        words := strings.Fields(line)
        if len(words) == 2 && words[0] == name {
            value, _, _ := strings.Cut(words[1], "(") // 4.506(2) becomes 4.506
            return strconv.ParseFloat(value, 64)
        }
    }
    return 0, fmt.Errorf("found no line %s with one value", name)
}

// Density gives g/cm³ from the units in the cell, their molar mass in g/mol,
// and the volume in Å³.
func Density(units, mass, volume float64) float64 {
    return units * mass / (0.602214076 * volume)
}
```

One detail is hidden in the first function. Crystal files often write `4.506(2)`, which means that the last digit is uncertain by 2. The line with `Cut` takes only what stands before the bracket. A program that does not know this habit stops here, and that is still better than one that reads 45062.

## Let the ice float {#sec:dbs-density}

How do we test a record from far away, if we have no other record? We need a law that ties its numbers together, and something that we know already. For a crystal there is a good one. The cell is a small box. We know what is in it, and we know how large it is. So we know the density.

::: law law:dbs-density (The density of a crystal from its cell) {lean="none: it is a mass divided by a volume, for a cell that repeats"}
A crystal with $Z$ units of the formula in a cell with the volume $V$ has the density

$$\rho = \frac{Z M}{N_\mathrm{A} V}.$$ {#eq:dbs-density}

Here $M$ is the molar mass and $N_\mathrm{A} = \qty{6.02214076e23}{1/mol}$. It holds for a crystal without holes, in which each cell is filled in the same way.
:::

There is nothing deep in it. $Z M / N_\mathrm{A}$ is the mass of what lies in one box, and the crystal is made of nothing but such boxes. The volume of the cell in cubic centimetres is a tiny number, so we use a trick with the units: $\qty{1}{Å^3} = 10^{-24}\,\mathrm{cm^3}$, and $6.02214 \times 10^{23} \times 10^{-24} = 0.602214$. This is the strange number in the function `Density`.

::: example ex:dbs-ice (Does the record float?)
The cell of ice has a volume of 129.171 Å³ and holds four molecules of water. What is the density?

*The mass in the cell.* $4 \times 18.015 = 72.06$ g for a mole of cells.

*The volume.* $0.602214 \times 129.171 = 77.789$ cm³ for a mole of cells.

*Divide.* $72.06 / 77.789 = \qty{0.926}{g/cm^3}$.

*Compare.* Ice at 0 °C has 0.917 g/cm³ [@iapws2009]. The crystal was measured at −30 °C, and cold ice is a little denser. The two agree to about 1 percent. And 0.926 is less than 1, so the crystal would float.

*What would a mistake look like?* If somebody had typed $Z$ = 2, we would get 0.463, which is only half of the ice that you know. With $Z$ = 8 it is 1.853, and this ice would go down like a stone. Nobody needs a table to see that.
:::

::: figure fig:dbs-density-test {fig=f5-12-density-as-a-test width=1}
The density that comes out for two, four and eight molecules in the cell. The band is the density of ice from an independent formula. Only one point lies in it.
:::

::: figure fig:dbs-cell {fig=f5-12-cell-of-ice width=0.8 interactive=cell-of-ice}
The cell of ice with its four oxygen atoms. All four lie inside the box, two near the bottom or the top and two near the middle. Turn it and count. Only the oxygens are drawn. Data: Goto, Hondoh and Mae [@goto1990].
:::

This test is strong for some mistakes and blind for others. It sees a wrong $Z$, a wrong edge, two digits that changed places in the volume. It does not see the temperature. And it does not see where the atoms sit. In this same file, one oxygen and one hydrogen are 1.001 Å apart, while the summary of the paper says 0.82 Å for the same bond. We noticed this when we worked with the same crystal in Volume F1. We do not know which of the two is a slip, or whether there is a good reason. The density is the same in both cases, because an atom that moves inside the box does not change the mass of the box.

So a test that a record passes makes it better, but not perfect. Say what you tested. "The density of the cell agrees to about 1 percent" is a good sentence. "The record is right" is not.

::: figure fig:dbs-check-cell {fig=f5-12-check-cell width=1}
For question 2 of the check below. Three cells with the density that somebody measured on a balance. One of them does not fit.
:::

::: check chk:one-crystal-from-far-away
1. What did we do by hand before the program asked its first real question?
2. Compute the density for each of the three cells in @fig:dbs-check-cell. Which record has a mistake, and what could it be?
3. The program ran on two days. Why did the second run send no question, not even for the page of rules?
4. A record of ice gives the right density. Name two things in it that could still be wrong.
:::
