---
title: The Band as a Ruler
---

## A number for each neighbour {#sec:tol-number}

$\ce{Ni(CO)3L}$ has three carbon monoxide, and they swing together. For three equal neighbours at one side of a tetrahedron the light finds two bands. In one, with the sign $\mathrm{A_1}$, all three get longer and shorter in step. In the other, with the sign $\mathrm{E}$, they swing against each other. The first stands higher and is a sharp, single line. Tolman took this one.

::: definition def:tol-electronic-parameter (Electronic parameter) {lean="none: a definition, with nothing to prove"}
The **electronic parameter** of a neighbour L is the place of the $\mathrm{A_1}$ band of the carbon monoxide in $\ce{Ni(CO)3L}$, in cm⁻¹. A low parameter means that L leaves the metal rich in electrons.
:::

It is often called TEP, for Tolman electronic parameter. By 1970 he had it for seventy neighbours [@wikipediatolmanelectronic2026]. The phosphines of this chapter lie between 2056 and 2115. We did not open Tolman's own papers. The bands here come from the slides of a course [@eliasmetalcarbonyls] which do not name the paper behind them. The angles of the next section come from a paper of 2019 that prints Tolman's values.

## How much is that? {#sec:tol-how-much}

A shift of 55 on 2000 looks small. How much softer does the spring get? Between two atoms that swing, the stiffness $k$ goes with the *square* of the number, as for each ball on a spring. For carbon monoxide, with the masses of carbon and oxygen put in,

$$k = \left(\frac{\tilde\nu}{49.75\ \mathrm{cm^{-1}}}\right)^2\ \mathrm{N/m}$$ {#eq:tol-stiffness}

::: example ex:tol-stiffness-of-a-report (Five percent)
*The question.* How stiff is the spring between carbon and oxygen beside the best giver of the ruler, 2056, and beside the poorest, 2111?

*The way.* $2056/49.75 = 41.33$, and its square is 1708. $2111/49.75 = 42.43$, and its square is 1800. In newton per metre these are 1708 and 1800.

*The answer.* The best giver makes the three springs softer by 92 of 1800, that is 5 percent. Free carbon monoxide has 1856.

*What it means.* The report is weak, but the ruler is fine. A band can be read to about one cm⁻¹, and from the best giver to the poorest it is 55. The number 5 percent is also a warning. The fourth neighbour changes the metal a little. It does not turn nickel into another element.

*One caution.* The three springs swing together, so one band is not the stiffness of one spring. We compare like with like here, and for this the short formula is good enough.
:::

## The three groups add up {#sec:tol-add}

What does a mixed phosphine do, with one hydrogen atom and two benzene rings? Try the simplest thing: each group brings its own part, wherever it stands.

::: figure fig:tol-groups-add {fig=i3-06-groups-add-up width=1}
The parameter with none, two and three benzene rings in the place of the hydrogen atoms of $\ce{PH3}$ [@eliasmetalcarbonyls]. The line joins the two ends. The open circle is a forecast and no measured value.
:::

If the parts add up, a phosphine with one group A and two groups B lies on the straight line between the two pure ones:

$$\tilde\nu(\ce{PAB2}) = \frac{\tilde\nu(\ce{PA3}) + 2\,\tilde\nu(\ce{PB3})}{3}$$ {#eq:tol-groups-add}

For $\ce{PH(C6H5)2}$ this gives $(2083.2 + 2 \times 2068.9)/3 = 2073.7$. Measured is 2073.3. That could be luck, so we tried it on two others that we found in another paper [@hu2021].

| Phosphine | From the line | In the source |
| --- | ---: | ---: |
| $\ce{PH(C6H5)2}$ | 2073.7 | 2073.3 |
| $\ce{P(CH3)2C6H5}$ | 2065.7 | 2065.3 |
| $\ce{P(C2H5)2C6H5}$ | 2064.1 | 2063.7 |

Each time the line is too high by 0.4. That is less than a band can be read in an ordinary spectrum. So with a short list of single groups you can foretell a long list of mixed phosphines. This is worth more than any single number in this chapter, because a chemist wants to know the value *before* there is a substance.

## One number for two things {#sec:tol-two-things}

Now the weak side of the ruler. Until here we have spoken as if a phosphine only gives. But a phosphorus atom has empty clouds too. They stand against its own bonds to the three groups, and a metal can lean into them as it leans into carbon monoxide. The more the groups pull, the lower these clouds lie, and the more a phosphine *takes*.

::: figure fig:tol-two-effects {fig=i3-06-sum-of-two-effects width=1}
Two ways to the same number. Left a phosphine that gives much and takes a little back. Right one that gives less and takes nothing. The heights are chosen, to show the idea.
:::

The carbon monoxide does not see who took what. It reports how rich the metal is at the end, when all have given and taken. So the parameter is a *sum*. $\ce{PF3}$ stands at 2111, close to the place of a neighbour that gives a little and takes a lot, as carbon monoxide itself does. Whether the giving is small or the taking is large, this one number cannot tell.

::: pitfall pit:tol-poor-giver (A high number is not the same as a poor giver)
"2111, so $\ce{PF3}$ gives almost nothing." The number says that the metal beside $\ce{PF3}$ is poor in electrons. This can come from little giving, from much taking, or from both. Say what the ruler says: "the metal is poorer".
:::

## Three at a time {#sec:tol-seven}

If the idea is right, three phosphines should do more than one, and on another metal too. Molybdenum with three carbon monoxide and three equal neighbours L, all three on one side, is a good test. There we have both bands.

::: figure fig:tol-seven {fig=i3-06-seven-molybdenum width=1}
Seven complexes $\ce{Mo(CO)3L3}$ with the three L on one side. For each: the upper and the lower band, their mean, and the gap between them [@eliasmetalcarbonyls]. "Dien" is a chain with three nitrogen atoms that holds three places by itself.
:::

::: example ex:tol-seven-complexes (Nine times the report)
*The question.* What happens to the bands from the left end of @fig:tol-seven to the right?

*The way.* Take the mean first. The lower band stands for two ways to swing, so it counts twice. For $\ce{PF3}$: $(2090 + 2 \times 2055)/3 = 2067$. For pyridine: $(1888 + 2 \times 1746)/3 = 1793$. Then the gap: $2090 - 2055 = 35$, and $1888 - 1746 = 142$.

*The answer.* The mean falls by 274, and the gap grows from 35 to 142.

*What it means.* Three neighbours at a time move the report much more than one. And look at the right end. There no phosphorus stands any more, only nitrogen. Nitrogen has no low empty clouds here, or hardly any, so it gives and takes little back. The three carbon monoxide have to take all that the metal is rich in. The gap tells the same story: the more the metal gives to one carbon monoxide, the more the others feel it.
:::

Do not lay the numbers of molybdenum on the ruler of nickel. Another metal, three neighbours in place of one, and another solvent perhaps: each ruler has its own zero. But the *order* is the same. $\ce{PF3}$, $\ce{PCl3}$, $\ce{P(OCH3)3}$, $\ce{PPh3}$: so it goes on nickel, and so it goes here.

::: figure fig:tol-check-cannot {fig=i3-06-check-what-it-cannot-say width=1}
For the check: copy the five boxes and write yes or no.
:::

::: check chk:tol-cannot-say
1. Answer the five questions of @fig:tol-check-cannot. Give a reason of one line for each no.
2. Foretell the parameter of $\ce{P(CH3)(C6H5)2}$ from 2064.1 for three methyl groups and 2068.9 for three benzene rings.
3. Which of the two gives the metal more, the phosphine of question 2 or $\ce{PH(C6H5)2}$?
:::
