---
title: A charged ball
---

Our first model of an ion in water has no water molecules at all, and hardly an ion. It is a ball with a charge in a smooth body. In this section you compute what the ball gains, answer the prediction with one line, and see where the model leans on a number that nobody has measured.

## The work to charge a ball {#sec:sur-charge}

How strongly does water hold a chloride ion? Two collections of measured values say 340 and 373 kJ/mol [@joung2008]. That is as much as a good covalent bond. And there is no bond here, only a crowd of small molecules that turn toward the ion.

To compute it, forget the small molecules. All that you keep from the water is one number, the relative permittivity $\varepsilon_\mathrm{r}$. It says how many times weaker the pull and push of charges are in the liquid than in empty space. Max Born used this picture for ions in 1920, and his trick is a thought in three steps. Take the charge off the ion in empty space. Put the ball without its charge into the liquid. Then charge it again there.

::: figure fig:sur-charge-a-ball {fig=q2-08-charge-a-ball width=1}
A ball gets its charge in small portions. The first one costs nothing. Each later one is pushed away by those that are there already. In a liquid the push is weaker, so the same charge costs less work.
:::

A real charge does not come in portions smaller than an electron. In a thought it may, as in @fig:sur-charge-a-ball, and the result depends only on the start and the end.

::: derivation der:sur-born (The ball of Born) {lean="none: one integral over the charge, and the difference of two such works"}
A ball has the radius $r$ and carries the charge $q'$ already. From outside, a charge that is spread evenly on a ball acts as if it sat in the middle. Bring a small portion $\mathrm{d}q'$ from far away to the wall. By the law of Coulomb (@eq:bon-coulomb), weakened by $\varepsilon_\mathrm{r}$, this costs
$$ \mathrm{d}w = \frac{q'\,\mathrm{d}q'}{4\pi\varepsilon_0\varepsilon_\mathrm{r}\, r}. $$
Add up all portions from 0 to the full charge $q$. The sum of $q'\,\mathrm{d}q'$ is $q^2/2$, so
$$ w = \frac{q^2}{8\pi\varepsilon_0\varepsilon_\mathrm{r}\, r}. $$
In empty space $\varepsilon_\mathrm{r} = 1$. You get back the work of empty space and pay the work in the liquid. For one mole of balls the difference is
$$ \Delta G = -\frac{N_\mathrm{A}\, q^2}{8\pi\varepsilon_0\, r}\left(1 - \frac{1}{\varepsilon_\mathrm{r}}\right). $$ {#eq:sur-born}
The middle step, to carry the ball without a charge into the liquid, is counted as free.
:::

Look at the half. Two *finished* charges at a distance $r$ have $q^2/(4\pi\varepsilon_0 r)$, and the ball has half of that. The reason is in the figure. The first portions found nobody who pushed.

Test the half without calculus. Bring the charge in ten equal portions, each a tenth. The first finds 0 on the ball, the second 0.1, the last 0.9. The sum of $0.1 \times (0 + 0.1 + \dots + 0.9)$ is 0.45. With a hundred portions it is 0.495. You see where it is going.

::: example ex:sur-chloride (A chloride ion in three liquids)
*In a crystal a chloride ion with six neighbours has a radius of 181 pm [@shannon1976; @shannonpymatgen2023]. What does a ball of this size with one charge gain in water, in a liquid with $\varepsilon_\mathrm{r} = 10$, and in one with $\varepsilon_\mathrm{r} = 2$?*

*Before the bracket.* You know one number by heart: two single charges 100 pm apart have 1389.4 kJ/mol. The ball has half of that, and 181 pm in place of 100:
$$ \frac{\qty{1389.4}{}}{2} \times \frac{100}{181} = \qty{383.8}{kJ/mol}. $$
This is the work to charge the ball in empty space, and no liquid can give back more.

*The bracket.* For water it is $1 - 1/78.4 = 0.987$, for 10 it is 0.900, and for 2 it is 0.500.

*The gains.* In water 378.9 kJ/mol, in the second liquid 345.4, in the poor solvent 191.9.

*Compare.* The published values for chloride are 340 and 373 kJ/mol. The ball in a smooth body gives 379. For a model with two numbers in it that is a good day.
:::

The program has the same line, with the constants in place of your 1389.4:

```go file=examples/Q2/born/born.go region=ball
// Gain is the change of the Gibbs energy in kJ/mol of a ball with the charge q
// (in elementary charges) and the radius r (in pm). It goes from empty space
// into a liquid with the relative permittivity eps.
func Gain(q, r, eps float64) float64 {
    charging := pair * q * q / (2 * r) // the work to charge it in empty space
    return charging * (1/eps - 1)
}
```

## Half of it at two {#sec:sur-half}

Now you can answer the prediction. The gain in the poor solvent is 191.9, and in water it is 378.9. That is 51 percent, so C is right. Did you write A? Most people think of the permittivity as a strength: 78 is forty times 2, so water should do forty times as much. But the formula does not have $\varepsilon_\mathrm{r}$ in it. It has $1 - 1/\varepsilon_\mathrm{r}$.

::: law law:sur-half (Half of the gain at two) {lean="none: it reads the bracket of the formula of Born at two places"}
A ball with a charge loses the share $1 - 1/\varepsilon_\mathrm{r}$ of its work of charging when it goes from empty space into a smooth body. At $\varepsilon_\mathrm{r} = 2$ half of the largest possible gain is there. At 10 it is nine tenths, and at 78 it is 98.7 percent.
:::

Think of $1/\varepsilon_\mathrm{r}$ as what is *left* of the trouble. In empty space all of it is there. A liquid with 2 leaves half. A liquid with 10 leaves a tenth, and water leaves about an eightieth. From 10 to 78 you can win only what the first liquid has left over.

::: figure fig:sur-gain-against-epsilon {fig=q2-08-gain-against-epsilon width=1 interactive=gain-against-epsilon}
The gain of a ball with one charge and a radius of 181 pm against the relative permittivity of the liquid. It climbs steeply and then lies almost flat. Slide the permittivity from 1 to 80.
:::

::: misconception mis:sur-proportional (Twice the permittivity gives twice the gain)
"Water has 78 and ethanol 24, so water holds an ion three times as strongly." The step from empty space to ethanol gives 95.9 percent of the largest possible gain, and the step from ethanol to water another 2.8 percent. We found no study that asks how many learners think so. The word *strength* invites it. @sec:sur-half has the bracket that decides. In @fig:sur-error-epsilon both ideas are drawn on the same axes.
:::

::: figure fig:sur-error-epsilon {fig=q2-08-error-epsilon-proportional width=1}
Two ideas about one ball. The straight line gives the liquid with 40 half of the gain of water. The curve gives it almost all.
:::

So a liquid with 20 and a liquid with 78 are nearly the same for the ball of Born. In a glass they are not. Table salt dissolves well in water and hardly at all in alcohol. Keep this. A model that sees almost no difference where a glass shows one is missing something. @sec:sur-hydrogen-bond-lost comes back to it.

## Where does the gain sit? {#sec:sur-where}

The formula puts the gain on the ball. But the ball is the same in the gas and in the liquid. What changes is the space around it, and you can ask how far out this goes.

::: figure fig:sur-field-in-the-sea {fig=q2-08-field-in-the-sea width=1}
Left: the field around the ion in empty space and in a smooth body with $\varepsilon_\mathrm{r} = 5$. Fewer lines mean a weaker field. Right: the share of the gain that is collected up to a distance from the middle.
:::

The charge that lies inside a ball of radius $R$ does not know how the space beyond is filled. So use the formula with $R$ in place of $r$, and you have the part of the gain that comes from beyond $R$. It is $r/R$ of the whole.

::: example ex:sur-where (The first layer pays half)
*How much of the gain of a chloride ion comes from the space between 181 pm and 362 pm?*

*From beyond.* The space beyond $R = 362$ pm gives $r/R = 181/362 = 0.50$ of the whole.

*From the layer.* So the layer between the two distances gives the other half, 189 kJ/mol.

*Compare with real water.* The layer is 181 pm thick. A water molecule is about 280 pm from its neighbour in the liquid. So in this layer there is room for *one* row of molecules, and not a full one.
:::

Stop at this result. The smooth body is a good description of a crowd of molecules seen from far away. And half of the answer comes from the few molecules that touch the ion, where nothing is smooth. Two of these molecules are as different from two spoonfuls of a smooth body as two people are from a crowd. That the ball of Born works for chloride is partly luck, and now you know where to look when it fails.

## A radius that nobody measures {#sec:sur-radius}

There are two numbers in the formula. The permittivity can be measured in a glass. And the radius?

::: example ex:sur-radius (A small ball and a large one)
*What does a ball with one charge gain in water, if its radius is 200 pm? And if it is 100 pm?*

*The large one.* $694.7 \times 100/200 \times 0.987 = \qty{342.9}{kJ/mol}$.

*The small one.* $694.7 \times 0.987 = \qty{685.8}{kJ/mol}$.

*What a small change does.* A radius of 190 pm in place of 200 gives 360.9. A step of 5 percent in the radius moves the gain by 18 kJ/mol. In an equilibrium constant that is more than a factor of 1000.
:::

Now give the formula five ions, each with its radius in a crystal. The program prints the ball, two published collections, and the radius that the ball *should* have to give the mean of the two.

```go file=examples/Q2/cmd/08-born/main.go region=table
func table() {
    fmt.Println("ion   crystal    ball       published     fits")
    for _, ion := range ions {
        first, second := 4.184*ion.Schmid, 4.184*ion.Marcus
        ball := born.Gain(1, ion.Radius, water)
        fits := born.Radius(1, (first+second)/2, water)
        fmt.Printf("%-4s %5.0f pm %7.1f  %6.1f  %6.1f  %4.0f pm\n",
            ion.Name, ion.Radius, ball, first, second, fits)
    }
}
```

```text
$ go run ./Q2/cmd/08-born
A chloride ion, 181 pm, in kJ/mol
eps   1.0      0.0
eps   2.0   -191.9
eps   5.0   -307.0
eps  10.0   -345.4
eps  20.0   -364.6
eps  78.4   -378.9

ion   crystal    ball       published     fits
Li+     76 pm  -902.4  -476.1  -474.9   144 pm
Na+    102 pm  -672.4  -371.1  -364.8   186 pm
K+     138 pm  -497.0  -297.9  -295.0   231 pm
F-     133 pm  -515.7  -500.8  -464.8   142 pm
Cl-    181 pm  -378.9  -372.8  -340.2   192 pm
```

::: figure fig:sur-gain-against-radius {fig=q2-08-gain-against-radius width=1}
Five ions with one charge. The curve is the formula of Born for water. The filled circles stand at the radius of the crystal and at the published gain, with a bar between the two collections [@joung2008].
:::

The negative ions sit near the curve, and the positive ones far above it. For lithium the ball is wrong by almost a factor of two. Read the last column, and a pattern appears. The positive ions need a ball that is 68, 84 and 93 pm larger than in the crystal. The negative ones need only 9 and 11 pm more. Water has a big oxygen atom and two small hydrogen atoms, and it turns the oxygen side to a plus and a hydrogen atom to a minus. So its charges cannot come as close to a positive ion as to a negative one. The smooth body knows nothing of this. All of it has to go into the radius.

That is the honest state of the model. The radius of the hole is a number that you *choose* so that the answer comes out right, and a program for solvents holds a list of such radii.

And look at the two published columns once more. They agree for the positive ions within 7 kJ/mol, and for the negative ones they are 33 and 36 apart. How can two tables of measurements differ so much? You cannot dissolve chloride ions without something positive. What an experiment gives is the value of a whole salt. How it is divided between the two ions is a decision [@duignan2017]. In some tables all positive ions lie 50 to 60 kJ/mol lower than here, and all negative ones as much higher. Our two collections divide in nearly the same way, but they start from different values for a proton and a hydroxide ion together, and that lands on the negative side [@joung2008]. So even the target has an error bar of tens of kJ/mol. You met the same trouble in P7, where a single electrode has no measured potential (@def:abs-absolute-potential).

::: figure fig:sur-check-which-liquid {fig=q2-08-check-which-liquid width=1}
Four liquids and their relative permittivities [@wikipediapermittivity2026]. The four bars show the share of the largest possible gain, and their names are missing.
:::

::: check chk:a-charged-ball
1. Give each bar in @fig:sur-check-which-liquid its liquid: water, ethanol, acetic acid, hexane.
2. Which two liquids can you not tell apart with this model, if your bars are drawn by hand?
3. An ion with the charge +2 has the same radius as one with +1. How much more does it gain?
4. A friend says: "The gain is spread evenly through the glass." What do you answer?
:::
