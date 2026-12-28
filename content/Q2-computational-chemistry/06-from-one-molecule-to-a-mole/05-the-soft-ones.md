---
title: The soft ones
---

In the opening table one row was off. All the other rows came from the same sums and the same kind of measured numbers. So the fault sits in the molecule, or in what we assumed about it. This section finds it. On the way you learn the most useful habit of the chapter: *look at the lowest waves first.*

## A spring that never ends {#sec:ens-soft}

Take a spring and make it softer and softer. The levels come closer. More of them are open at room temperature, and the entropy grows. Where does it stop?

::: law law:ens-low-wave (The entropy of a soft spring has no roof) {lean="none: the limit of a function for a small wave is a problem of this chapter, and that nature stops earlier is a fact"}
For a wave far below 207 cm⁻¹ at room temperature, that is for $x = hc\tilde\nu/(kT) \ll 1$,
$$ S_\mathrm{shake} \approx R\,(1 - \ln x). $$ {#eq:ens-soft}
As $\tilde\nu$ goes to zero, this entropy grows without limit. Each time the wave is halved, $R\ln2 = 5.8$ J/(mol K) come in addition.
:::

::: example ex:ens-soft (Five soft waves)
@eq:ens-shake gives for one wave at 298.15 K:

| wave in cm⁻¹ | $S_\mathrm{shake}$ in J/(mol K) | $TS$ in kJ/mol |
| ---: | ---: | ---: |
| 200 | 8.92 | 2.66 |
| 100 | 14.45 | 4.31 |
| 50 | 20.16 | 6.01 |
| 20 | 27.76 | 8.28 |
| 10 | 33.52 | 9.99 |

*Look back.* The step from 20 to 10 cm⁻¹ moves $G$ by $9.99 - 8.28 = \qty{1.7}{kJ/mol}$. Compare it with the step from 3000 to 2990 cm⁻¹, which moves only the zero-point energy, by 0.06 kJ/mol. The same ten wavenumbers cost almost thirty times as much at the soft end.
:::

This would not hurt if we knew the soft waves well. We know them worst of all. A program computes a curvature, and the wavenumber is its *square root*. Suppose the curvature is off by a small amount that would turn 20 cm⁻¹ into 10. The squares are 400 and 100, so the amount is 300 cm⁻². Put the same amount on a stiff wave: $\sqrt{3000^2 - 300} = 2999.95$ cm⁻¹. You would never see it. *A noise that no one sees in a stretch changes a soft wave by half.*

(The 300 cm⁻² are our invention for this sum. How large the noise is in a real run, we will show with acetone, whose two $\ce{CH3}$ groups turn easily. That run has not ended, see @rem:ens-to-come.)

Where does such noise come from? The search for the minimum stops when the slope is small, not when it is zero (Chapter 4). And a functional is summed over points in space, a grid, and a coarse grid feels different when the molecule turns against it. Both errors are small beside a stiff bond. Both are large beside a soft twist.

## A twist is not a spring {#sec:ens-twist}

The noise is only half of the trouble. Suppose you knew the soft wave perfectly. Would the formula then be right? Look at what a soft wave *is*.

::: figure fig:ens-twist-is-not-a-spring {fig=q2-06-twist-is-not-a-spring width=1}
The energy of ethane when one $\ce{CH3}$ group turns against the other, from the measured barrier of 12.25 kJ/mol [@cccbdbrotation2022]. The curve has three equal valleys. The broken line is the parabola with the same curvature at the bottom, which the formula puts in its place. The horizontal lines are the lowest levels in the curve.
:::

A soft wave is most often a twist: a group turns about a single bond. Its curve goes up, over a hill and down again, and after one turn it is back. The parabola of the spring goes up for ever. At the bottom the two agree. Halfway up the hill they part. A spring has endless room. A turning group has 360 degrees, and no more.

So the entropy of a twist has a roof. When the hill sinks to nothing, the group turns freely, and a free turn has a finite entropy. For the $\ce{CH3}$ group of ethane that would be 12.09 J/(mol K). The spring formula goes through this roof and climbs on.

::: figure fig:ens-entropy-runs-away {fig=q2-06-entropy-runs-away width=1}
$TS$ of one soft wave at 298.15 K. Solid: the formula of the spring, which climbs without end. Dashed: a free turn whose moment belongs to the wave. The third line goes from one to the other, with equal weights at 100 cm⁻¹.
:::

For ethane the spring does little harm. The measured twist lies at 289 cm⁻¹, and the levels in the true curve give 6.92 J/(mol K), where a spring of 289 cm⁻¹ gives 6.19. The difference of 0.73 is only 0.2 kJ/mol in $TS$. *Keep the number 0.73. You will meet it again soon.* P6 has the same comparison with sums over states (@sec:keq-loose-parts). The great trouble starts under about 100 cm⁻¹.

## Three repairs {#sec:ens-repairs}

What can you do with a soft wave? You can leave it. You can lift it: all waves under a limit get the value of the limit. Truhlar's group works with this [@ribeiro2011; @goodvibes2026]. Or you can mix. This is the way of Stefan Grimme, who treated low waves as free turns when he computed how two molecules hold each other in a solution [@grimme2012].

::: law law:ens-mix (The mixing rule) {lean="none: a recipe that people chose, with a limit that differs between programs"}
The entropy of a soft wave is
$$ S = w\,S_\mathrm{shake} + (1-w)\,S_\mathrm{free}, \qquad w = \frac{1}{1 + (\tilde\nu_0/\tilde\nu)^4}, $$ {#eq:ens-mix}
where $S_\mathrm{free}$ is the entropy of a free turn whose moment of inertia belongs to the wave, and $\tilde\nu_0$ is a limit, often 100 cm⁻¹.
:::

The weight $w$ is nearly 1 for a stiff wave, so nothing happens there. It is one half at the limit, and it goes to zero for a soft wave. The fourth power makes the change quick. This is the *quasi harmonic correction* in its usual form.

```go file=examples/Q2/states/states.go region=mixed
// Free gives the entropy of a free turn whose moment belongs to the wave (Grimme 2012).
func Free(wave, T float64) float64 {
    const large = 1e-44 // kg m2, the moment is held under this value
    moment := planck / (8 * math.Pi * math.Pi * wave * light)
    moment = moment * large / (moment + large)
    states := math.Sqrt(8*math.Pow(math.Pi, 3)*moment*boltzmann*T) / planck
    return R * (math.Log(states) + 0.5)
}

// Mixed goes from the free turn to the spring. The two have equal weight at 100/cm.
func Mixed(wave, T float64) float64 {
    w := 1 / (1 + math.Pow(100/wave, 4))
    return w*Shake(wave, T) + (1-w)*Free(wave, T)
}
```

With the mixing rule the wave at 50 cm⁻¹ has $TS$ = 4.51 in place of 6.01 kJ/mol, and the one at 10 cm⁻¹ has 6.41 in place of 9.99. The step from 20 to 10 cm⁻¹ now costs 0.9 kJ/mol and no longer 1.7. *The repair makes the result calmer. It does not make it right.*

Is the limit at least fixed? No. The program GoodVibes takes 100 cm⁻¹ if you say nothing [@goodvibes2026], and the page of `xtb` shows 50 cm⁻¹ [@xtbhessian2026]. That page prints one soft wave at 40.69 cm⁻¹ with $TS$ = 6.52 kJ/mol as a spring, 4.66 as a free turn and 5.23 mixed. With the limit of 100 cm⁻¹ our program makes 4.72 of it. Half a kilojoule per mole lies between two honest programs, for one wave. So a report names the rule *and* the limit.

::: definition def:ens-quasi-harmonic (Quasi harmonic correction)
A **quasi harmonic correction** is a rule that replaces the entropy of a soft wave by the entropy of something with a roof, or lifts the wave to a limit. It belongs in the methods paragraph: the name of the rule, its limit in cm⁻¹, and what was done with the heat of the same waves.
:::

## The odd row explained {#sec:ens-the-row}

Go back to the first picture. The odd row is ethane: our sum gives 228.41, and the table has 229.16 J/(mol K). We are 0.75 too low. Which of the three parts is guilty?

*The flight* asks only for the mass. It cannot be wrong.

*The turning* asks for the lengths of the bonds. If all of them were 1 % too long, the three constants would be 2 % too small, and the entropy would grow by $R\times0.03 = 0.25$ J/(mol K). To gain 0.75 we would need an error of 3 %, and this is far too much for a measured bond.

*The shaking* gives 8.93, and 6.19 of this come from one single wave. It is the lowest, at 289 cm⁻¹. It is the twist, and you know that a twist is no spring. Put 6.92 in the place of 6.19, and the sum is 229.14. The misfit has gone from 0.75 to 0.02.

::: figure fig:ens-the-row-explained {fig=q2-06-the-row-explained width=1}
Our sum for ethane minus the table [@cccbdb2022], with three ways to treat one wave. The bands are measured, the constants of turning come from a structure, and the levels come from the measured barrier [@cccbdbrotation2022].
:::

The last bar is a better hit than we have earned. The table gives its own value with an uncertainty of 0.10. And our 6.92 needs one more number: the constant for two ends that turn against each other. Each end has half of the moment of inertia of the whole, and two ends that turn against each other count as half of one end. So this constant is four times the constant of the long axis.

And here the page does not agree with itself. It prints 2.5197 cm⁻¹ for the long axis, from a collection of structures of 1998. It also prints the places of all atoms, from a book of 1966 [@cccbdb2022]. Do the sum over these places, and the three constants are 2.684, 0.664 and 0.664 cm⁻¹.

| Structure | hydrogen from the long axis, pm | twist constant, cm⁻¹ | turning | twist | misfit |
| --- | ---: | ---: | ---: | ---: | ---: |
| the three constants | 105.2 | 10.08 | 68.18 | 7.14 | $+0.20$ |
| the places of the atoms | 101.9 | 10.73 | 68.16 | 6.92 | $-0.04$ |

Table: Ethane with two structures from one page. The last three columns are in J/(mol K). Computed here.

We took 10.7 cm⁻¹, from the places. They are the better choice. A bond of 109 pm between carbon and hydrogen, as in methane, brings the hydrogen atoms to 102 pm from the axis. For 105 pm the bond would have to be 113 pm long, at the same angles. The turning hardly notices the change, because the long axis gets a larger constant and the two others smaller ones. *Believe that the twist takes away nearly all of the 0.75. Do not believe the 0.02.*

Look at the bar in the middle. The mixing rule hardly helps. At 289 cm⁻¹ the spring has the weight 0.986, so the rule leaves the wave as it is. It was made against waves that are too soft to believe. It knows nothing of hills. *What repaired ethane was a better question about the molecule, and not a rule.*

(We must add a warning about the 229.16. It is no reading of an instrument. The page names one book for it, a collection of tables of 1989, and it names the same book for the barrier [@cccbdb2022]. So somebody most likely made it from sums over levels, as we did, and with the same barrier. We did not open that book. So the last bar shows that the twist explains the row, and it does not prove the barrier.)

So much trouble for 0.2 kJ/mol! Why care? Because ethane is the smallest case. Take butane, $\ce{C4H10}$. It has three twists, and its middle bond has a new trick: the molecule can rest in three shapes, one straight and two bent. A program that computes one shape does not know the others. Chapter 7 finds what they add, $\qty{7.87}{J/(mol K)}$ (@ex:cnf-entropy). That is ten times the misfit of ethane, and 2.3 kJ/mol in $TS$. No rule for soft waves can find it.

What do we expect from our own run of butane? Its entropy from one shape should come out too low, and the missing shapes should be the largest part. The mixing rule lowers the entropy of each wave under about 200 cm⁻¹, so it may make the row *worse*. This is an expectation. The run has not ended, and it may tell us something else (@rem:ens-to-come).

::: check chk:the-soft-ones
1. The list of waves of a molecule, invented for this question, begins with 31, 74, 122, 263 and 790 cm⁻¹. Which of them would you look at before you believe the entropy, and why not the others?
2. A program finds a wave at 12 cm⁻¹, and with a finer grid at 25 cm⁻¹. By how much does $TS$ differ between the two without a repair? Use @eq:ens-soft.
3. Why does a wave of 1600 cm⁻¹ keep its entropy under the mixing rule?
:::
