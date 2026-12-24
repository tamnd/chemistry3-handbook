---
title: Which constant matters
---

A program with fifteen names and nine digits looks sure of itself. It is as good as the list and the constants that somebody gave it. Which of them should we look at twice?

## The answer to your prediction {#sec:eqc-predict-answer}

Double all constants of the table, only not the one of water. The pH moves from 7.601 to 7.612. That is nearly nothing. Many people expect a lot, since everything changed. So why?

Look at what holds the pH. In this water it is the pair with the largest amounts, $\ce{CO2}$ and $\ce{HCO3-}$. Take @eq:eqc-mass-action for both, and subtract one from the other:

$$ \mathrm{pH} = \lg K_{\ce{CO2}} - \lg K_{\ce{HCO3-}} + \lg \frac{[\ce{HCO3-}]}{[\ce{CO2}]} = \qty{16.681}{} - \qty{10.329}{} + \lg\frac{\qty{3.862}{}}{\qty{0.2176}{}} = \qty{7.601}{} . $$

Only the *difference* of the two constants counts. Double both, and it stays. Double one of them, and it moves by $\lg 2 = 0.30$. The program says that the pH then goes up by 0.24 for $\ce{CO2}$ and down by 0.23 for $\ce{HCO3-}$. It is a little less than 0.30, because the amounts give way.

::: figure fig:eqc-double-one {fig=f5-09-two-tables-two-answers width=1}
On the left is what the pH does when one constant is doubled, and what it does when all are. On the right is the calcium with a partner, with two values for the constant of one pair. Computed.
:::

So here is a question that you can put to any program: *change one number, and see what moves.* It costs nothing. It tells you which two or three numbers of a long table deserve your care, and which ones may be wrong without harm.

## Two tables that do not agree {#sec:eqc-two-tables}

The constants of our table come from a data file of PHREEQC, a program of the Geological Survey of the United States [@parkhurst2013]. Everybody may read it, and it comes with more than one data file. For fourteen of our species two of these files agree well enough. For the pair $\ce{CaHCO3+}$ they do not.

::: example ex:eqc-which-constant (Which of the two?)
The file `wateq4f.dat` gives $\lg K = 1.106$ for $\ce{Ca^{2+} + HCO3- <=> CaHCO3+}$ [@usgswateq4f2026]. With our stones that is $1.106 + 10.329 = 11.435$. The file `phreeqc.dat`, as it was in December 2026, has 6.27 for the way from our stones. How much does it matter, and whom do we believe?

*Does it matter?* The program says so:

```text
$ go run ./F5/cmd/09-two
lg K    salt     pH     with a partner
11.435  no     7.601    7.8 %
11.435  yes    7.584    5.6 %
 6.270  no     7.606    3.4 %
 6.270  yes    7.588    2.2 %
```

The pH moves by 0.005. Nobody would notice it. But the calcium with a partner falls from 7.8 to 3.4 percent (the lines without salt). If you want to know the pH, take any of the two. If you want to know the free calcium, you must decide.

*Whom do we believe?* 6.27 for our stones is $6.27 - 10.329 = -4.06$ for the pair itself. So it says that there are practically no such pairs. The other number has a history. A report from 1991 lists it as $1.11 \pm 0.07$, names the measurement of Plummer and Busenberg from 1982 as its source, and calls their set of constants the most precise and the best in agreement with itself [@ball1991; @plummer1982]. We could read only the abstract of the measurement, and its formula gives 1.106 at 25 °C. So we take 11.435. Why the other file has 6.27 we do not know.
:::

There is a second story in the same report. For $\ce{H+ + PO4^{3-} <=> HPO4^{2-}}$ it prints 12.5, and our data file has 12.346. Which one is right? Use the row of $\ce{H2PO4-}$. With 12.346 the constant between $\ce{H2PO4-}$ and $\ce{HPO4^{2-}}$ is $19.553 - 12.346 = 7.207$. With 12.5 it would be about 7.06. Bates and Acree measured this constant with great care in 1943, and they got 7.198 [@bates1943]. So we take the 12.5 for a slip or for a value that was rounded on the way. Nobody had to repeat a measurement to see this. One subtraction was enough.

::: misconception mis:eqc-constants-exact (Constants from a table are exact)
*The idea:* a number with three decimals in a printed table is a fact, like the number of letters in a word.

*What is true:* each constant is a measurement that somebody made, with an uncertainty, at one temperature and in one water. Others copied it, sometimes with a slip. The three decimals tell you how it was written and not how sure it is. The two tables of @ex:eqc-which-constant differ by a factor of a hundred thousand. How far this moves an answer, you see further on in @sec:eqc-shake. We found no study on how many people hold this idea.
:::

## Shake the constants {#sec:eqc-shake}

If the constants are not exact, how sure is our pH? You could follow each uncertainty through the equations with a pencil. There is an easier way. Move each constant a little, by chance and as far as its uncertainty allows. Solve. Do it again, a hundred times. Then look at the hundred answers.

::: figure fig:eqc-shake {fig=f5-09-shake-the-constants width=0.95}
A hundred answers for the well water. In each one all ten constants were moved by chance. The pH stays within a few hundredths, and the share of the calcium moves by a third of its value. Computed.
:::

The pH is $7.60$, and the hundred answers scatter by 0.015. The calcium with a partner is 7.8 percent, and they scatter by 0.7. Which constant does the most to the pH? Shake them one at a time. The two of $\ce{CO2}$ and $\ce{HCO3-}$ hold the pH, but they are known to 0.01, and together they give a scatter of only 0.008. The one of the pair $\ce{CaCO3}$ is known to 0.14, and by itself it gives 0.013. So a constant that matters little can do more harm than one that matters much, if nobody knows it well.

For four of the ten constants the report has no uncertainty, and there we took a guess of our own. The notes at the end of the chapter have the list.

But be careful. This tells you what the uncertainty of the *numbers in the list* does. It tells you nothing about what is not in the list.

## What the list does not have {#sec:eqc-missing}

Take $\ce{CaHPO4}$ out of the list and solve again. The program runs, all totals fit, the charge is zero, and the pH moves by only 0.02. But the $\ce{HPO4^{2-}}$ is now 0.072 mmol/L instead of 0.041. Nearly twice as much, and no test has noticed.

::: figure fig:eqc-missing {fig=f5-09-missing-species width=1}
The phosphate of the well water with the full list and with a list that lacks one pair. All tests pass in both. Computed.
:::

::: misconception mis:eqc-not-listed (What the program does not list is not there)
*The idea:* the program would tell me if there were something else in the water.

*What is true:* the program knows the 15 names that you gave it, and it divides the totals among them. If a species is missing, its share goes to the others, and every balance still closes. A program can find amounts. It cannot find names. For these you need chemistry, a second list to compare with, or a measurement (@lab:eqc-phosphate-buffers). And a balance that closes does not say that the water is good to drink: germs and nitrate are not on this list. We found no study on this idea.
:::

::: figure fig:eqc-error-found {fig=f5-09-error-program-found-it width=0.95}
The wrong idea and what is true. The program shares out what you give it among the names that you give it.
:::

What did *we* leave out? The data file has three more pairs from our stones: $\ce{CaOH+}$, $\ce{CaPO4-}$ and $\ce{CaH2PO4+}$. We put them in once, to see. The largest of them has 0.0037 mmol/L, and the pH goes from 7.601 to 7.595. So here we may leave them out, and now we know it. In a basic water it would be different.

## Salt changes the rules {#sec:eqc-salt}

One thing is still missing, and it moves every number a little. Ions in water have other ions around them. A cloud of the opposite charge makes each of them less eager to react. Our law uses the plain amounts, as if there were no cloud.

The size of the correction depends on all ions together, on the *ionic strength* $I = \frac{1}{2}\sum c_i z_i^2$. For our well water it is 5.87 mmol/L. How to correct, with the rule of Davies, is shown in the volume on quantitative analysis (@eq:act-davies). For a program it is little work: solve, compute $I$, correct the constants, solve again, until nothing moves.

```go file=examples/F5/bottle/salt.go region=salt
// SolveWithSalt is Solve with the rule of Davies for ions in salt water.
// It solves, finds the ionic strength, corrects the constants, and solves again
// until nothing moves.
func SolveWithSalt(species []Species, totals map[string]float64) (Result, error) {
    r, err := Solve(species, totals)
    if err != nil {
        return Result{}, err
    }
    for round := 0; round < 50; round++ {
        strength := Strength(species, r.Amounts)
        lg := Davies(strength)
        r, err = Solve(corrected(species, lg), totals)
        if err != nil {
            return Result{}, err
        }
        r.atPH = lg // a pH is read with the activity of H+, and H+ has one charge
        if math.Abs(Strength(species, r.Amounts)-strength) < 1e-9 {
            return r, nil
        }
    }
    return Result{}, fmt.Errorf("the ionic strength does not settle in 50 rounds")
}
```

For the well water the pH goes from 7.60 to 7.58, and the calcium with a partner from 7.8 to 5.6 percent. You have seen this in the lines with `yes` in @ex:eqc-which-constant.

::: figure fig:eqc-salt {fig=f5-09-activities-left-out width=0.95}
How far the constant between H₂PO₄⁻ and HPO₄²⁻ moves in salt water, by the rule of Davies. The line goes on for more salt, but there the rule becomes worse. Computed.
:::

In a well or a lake the correction is small. In blood, in a buffer for a laboratory or in the sea it is not. In @sec:eqc-data-lab you will see how large it gets, with solutions whose pH somebody measured.

::: check chk:which-constant-matters
1. The pH of a solution is held by $\ce{NH4+}$ and $\ce{NH3}$. Which constant of @fig:eqc-table must be right?
2. All tests of a program pass. Name two faults that can still be there.
3. For which ion is the correction for salt larger, for $\ce{H2PO4-}$ or for $\ce{HPO4^{2-}}$? Why?
4. Two tables give 9.25 and 9.24 for the same constant. For which questions does this difference matter?
:::
