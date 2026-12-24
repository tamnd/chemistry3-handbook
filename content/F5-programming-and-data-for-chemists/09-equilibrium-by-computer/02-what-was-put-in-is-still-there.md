---
title: What was put in is still there
---

The table says how the amounts hang together. It does not say how much of anything is in the bottle. For that we need the recipe.

## One after another? {#sec:eqc-in-its-place}

Many people begin like this. "First the calcium takes the carbonate, because this reaction is strong. Then comes the ammonium, with what is left. Then the phosphate." It sounds like a queue in a shop. But in water nobody waits. All reactions run at the same time, forwards and backwards. At the end they are all at rest *together*, and each species is part of several of them.

::: misconception mis:eqc-one-after-another (The reactions go one after the other)
*The idea:* the strongest reaction goes first and takes what it needs, and the weaker ones follow, until the last one is done.

*What is true:* the order is in our calculation and not in the bottle. If you go through the reactions one by one, the second one changes what the first one had used, and you must begin again. You can do it in circles, and with patience you may even arrive. But the water has one state in which every reaction is at rest, and the program looks for this state directly, as you will see further on in @sec:eqc-count. We know of no study that has asked how common the idea is.
:::

::: figure fig:eqc-error-order {fig=f5-09-error-one-after-another width=1}
The wrong idea and what is true. On the left the reactions stand in a queue. On the right all of them share the same few stones at the same time.
:::

What does stay, whatever the reactions do? The stones. A calcium ion can be free, or with a partner. It cannot disappear.

::: figure fig:eqc-where-calcium {fig=f5-09-where-is-the-calcium width=1}
Two millimoles of calcium went into each litre, and they sit in four places. How much sits where is what we want to know. The sum we know already.
:::

$$ [\ce{Ca^{2+}}] + [\ce{CaHCO3+}] + [\ce{CaCO3}] + [\ce{CaHPO4}] = \qty{2.0}{mmol/L}. $$

In the language of @def:eqc-component this is short. Go down the column of calcium in @fig:eqc-table, multiply each number with the amount of its row, and add.

::: law law:eqc-totals (The totals) {lean="none: a law of nature, atoms are kept, written for the stones of a table"}
For each stone $j$ the sum over all species is what was put in, its total $T_j$:
$$ \sum_i a_{ij}\, c_i = T_j . $$ {#eq:eqc-totals}
It holds as long as nothing leaves the bottle and nothing comes in, also no gas and no solid.
:::

## The total of H⁺ {#sec:eqc-total-h}

For calcium this is easy to believe. What is the total of $\ce{H+}$? It is *not* the amount of $\ce{H+}$ in the water. It is the count of all letters $\ce{H+}$ in what you put in, with the same table. Each $\ce{HCO3-}$ brings one, each $\ce{CO2}$ two and each $\ce{OH-}$ minus one.

::: example ex:eqc-recipe (The recipe of the well)
Our water is a litre of pure water with 2.0 mmol of $\ce{Ca(HCO3)2}$, 0.2 mmol of $\ce{CO2}$ and 0.1 mmol of $\ce{(NH4)2HPO4}$. What are the five totals?

First take the salts apart: 2.0 $\ce{Ca^{2+}}$, 4.0 $\ce{HCO3-}$, 0.2 $\ce{CO2}$, 0.2 $\ce{NH4+}$ and 0.1 $\ce{HPO4^{2-}}$. Then count the letters.

| Put in | mmol/L | H⁺ | Ca²⁺ | CO₃²⁻ | PO₄³⁻ | NH₃ |
| --- | --: | --: | --: | --: | --: | --: |
| $\ce{Ca^{2+}}$ | 2.0 | | 2.0 | | | |
| $\ce{HCO3-}$ | 4.0 | 4.0 | | 4.0 | | |
| $\ce{CO2}$ | 0.2 | 0.4 | | 0.2 | | |
| $\ce{NH4+}$ | 0.2 | 0.2 | | | | 0.2 |
| $\ce{HPO4^{2-}}$ | 0.1 | 0.1 | | | 0.1 | |
| **Total:** | | 4.7 | 2.0 | 4.2 | 0.1 | 0.2 |

The total of $\ce{H+}$ is 4.7 mmol/L. The water has pH 7.6, so only 0.000025 mmol/L of it are free. Nearly every $\ce{H+}$ is inside a word.
:::

Can a total be below zero? For calcium never. For $\ce{H+}$ it can. Put 1 mmol of $\ce{NaOH}$ into a litre. It brings 1 mmol of $\ce{OH-}$, and in our language that is $-1$ mmol of $\ce{H+}$. A total below zero is no fault. It says that more was taken away than put in, as with a debt.

::: figure fig:eqc-total-of-h {fig=f5-09-total-of-h width=1}
Three bottles with 1 mmol/L of something in them. The total of H⁺ is above zero in the acid, zero in salt water and below zero in the base. The amount of H⁺ itself is above zero in all three.
:::

The program does this count with the same table, so you cannot count in one way and calculate in another:

```go file=examples/F5/bottle/bottle.go region=totals
// Totals says how much of each stone was put in. The recipe uses names of the list.
// Water in the recipe counts nothing, so leave it out.
func Totals(species []Species, recipe map[string]float64) (map[string]float64, error) {
    totals := map[string]float64{}
    left := len(recipe)
    for _, s := range species {
        amount, found := recipe[s.Name]
        if !found {
            continue
        }
        left--
        for stone, count := range s.Parts {
            totals[stone] = totals[stone] + float64(count)*amount
        }
    }
    if left > 0 {
        return nil, unknownName(species, recipe)
    }
    return totals, nil
}
```

It goes through the list. If a species is in the recipe, it adds the species' stones, each times the amount. `left` counts how many names of the recipe are still open. If one is left at the end, it is a name that the list does not have, and the function gives an error. A recipe with `Mg+2` would otherwise lose its magnesium in silence.

## Count the unknowns {#sec:eqc-count}

Do we know enough? We look for 15 amounts, so we need 15 equations. Ten species are words with more than one letter, or with a minus. Each gives one equation with a constant. And there are five totals. Ten and five are fifteen.

::: figure fig:eqc-count {fig=f5-09-count-the-unknowns width=1}
Fifteen unknowns and fifteen equations. If you know the five stones, you know everything. So there are only five unknowns.
:::

It gets better. Once you know the five numbers $x_j$, each of the 15 amounts follows from @eq:eqc-mass-action. So put the first law into the second one:

$$ \sum_i a_{ij}\, K_i\, 10^{\,\sum_k a_{ik} x_k} = T_j, \qquad j = 1 \ldots 5. $$ {#eq:eqc-five}

Five equations for five unknowns. A bottle with a hundred species from five stones would still have five unknowns. This is why stones are worth the trouble.

## The charge is a second look {#sec:eqc-charge}

Water has no charge. If you add up the plus charges of all ions and take away the minus charges, you get zero. But where is this rule in our equations? We have not used it.

It is hidden in the totals. In each row of the table the charge is the sum of the charges of its stones. Therefore the charge of the whole water is the sum of the totals, each times the charge of its stone:

$$ \sum_i z_i\, c_i = \sum_j z_j\, T_j . $$ {#eq:eqc-charge}

::: example ex:eqc-charge (Is the recipe neutral?)
For the well water the right side is, in mmol/L,
$$ \qty{4.7}{} \times 1 + \qty{2.0}{} \times 2 - \qty{4.2}{} \times 2 - \qty{0.1}{} \times 3 + \qty{0.2}{} \times 0 = \qty{4.7}{} + \qty{4.0}{} - \qty{8.4}{} - \qty{0.3}{} = 0. $$
So the water will be neutral, whatever the constants are.
:::

What is this check good for? It cannot find a wrong constant, because the constants are not in it. It cannot find a bad step of the program either. It finds a *recipe* that cannot be. Think of the label of a mineral water. If its plus and minus charges do not meet, an ion is missing on the label, or a number is wrong (@exr:eqc-mineral-water).

::: figure fig:eqc-charge-check {fig=f5-09-charge-as-a-check width=1}
Plus and minus of the well water, and the same recipe when somebody forgot the ammonium. The second pair of bars has a gap of 0.2 mmol/L. The numbers are computed.
:::

::: figure fig:eqc-check-totals {fig=f5-09-check-totals width=0.9}
For the check: a recipe and three totals. One of the totals is wrong.
:::

::: check chk:what-was-put-in-is-still-there
1. Which of the three totals in @fig:eqc-check-totals is wrong, and what should it be?
2. You blow 0.3 mmol of $\ce{CO2}$ into a litre of the well water. Which totals change, and by how much?
3. You put 1 mmol of $\ce{NaCl}$ into a litre of the well water. Which of the five totals change? Why does the program not need sodium and chloride for the pH here?
4. How many numbers do you need to know everything about a bottle with 40 species from 7 stones?
:::
