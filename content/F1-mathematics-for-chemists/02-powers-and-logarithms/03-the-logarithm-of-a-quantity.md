---
title: The logarithm of a quantity
---

The glass tip of a pH meter stands in a solution with 0.001 mol/L of hydrogen ions. The screen shows 3.00. Now write the same concentration in other units. It is 1 mmol/L, and it is 1000 µmol/L. The logarithms of the three numbers are $-3$, 0 and 3. The solution is the same each time. Which of the three does the meter use?

Look for the fault in the question before you choose. The numbers 0.001, 1 and 1000 are not the concentration. Each is only a part of it, and the unit is the other part.

## Divide first {#sec:lgs-reference}

Ten to which power is 0.001 mol/L? No power of ten is a concentration, so there is no answer. But you can ask: *how many times 1 mol/L is it?* It is 0.001 times 1 mol/L. Now the unit is gone, and 0.001 is a bare number. @fig:lgs-reference shows the two steps.

::: figure fig:lgs-reference {fig=f1-02-reference width=1}
From a concentration to a pH. First divide by the reference, and the unit cancels. Then ask for the power of ten, and turn the sign.
:::

The quantity that you divide by is the [reference]{.idx}. For the pH, chemists have agreed on 1 mol/L:

$$ \mathrm{pH} = -\log_{10}\frac{[\ce{H+}]}{\qty{1}{mol/L}}. $$ {#eq:lgs-ph}

The square brackets mean "the concentration of". The minus sign is there because most solutions have less than 1 mol/L of hydrogen ions. Without it, almost each pH would be negative.

Try the three units again. 1 mmol/L divided by 1 mol/L is one thousandth. 1000 µmol/L divided by 1 mol/L is one thousandth too. The pH is 3 each time, and the choice of the unit no longer matters.

Most books print $\mathrm{pH} = -\log_{10}[\ce{H+}]$. They mean @eq:lgs-ph and leave out the reference to save ink. You can do the same, if you put the concentration into mol/L first. (A pH meter answers to a slightly different quantity, the activity. In thin solutions the two agree, and P2, Chapter 8, tells more.)

The same silent division stands in other places. A logarithm can take only a pure number, so behind each logarithm of a quantity there is a reference. When you meet a new one, ask: divided by what?

What if the chemists had agreed on 1 mmol/L? Then each pH in the world would be lower by 3. But the step from one solution to another would be the same as now. Call the two concentrations $a$ and $b$, and the reference $r$. By the rule for quotients, @eq:lgs-quotient,

<!-- chb:allow U003, U004 a, b and r are concentrations, and only their quotients stand in a logarithm -->
$$ \log_{10}\frac{a}{r} - \log_{10}\frac{b}{r} = \log_{10}\left(\frac{a}{r} \cdot \frac{r}{b}\right) = \log_{10}\frac{a}{b}. $$ {#eq:lgs-difference}

The reference has cancelled. So one pH needs a reference, but a *difference* of two pH values does not. A difference is a factor, and nothing else.

## What 0.30 means {#sec:lgs-factor}

@fig:lgs-ph-three-views has two solutions, one of pH 3 and one of pH 5. By eye you cannot tell them apart. The difference is 2, so the ions differ by the factor $10^2$, which is 100.

::: figure fig:lgs-ph-three-views {fig=f1-02-ph-three-views width=1}
Two clear solutions. In a cube with edges of 55 nm there are 100 hydrogen ions at pH 3, on average, and one at pH 5. The cube also holds more than five million water molecules, and they are not drawn.
:::

Now a smaller difference. Suppose the pH of a solution falls from 5.00 to 4.70. That looks like nearly nothing. But the difference is 0.30, and 0.30 is the length of 2 on the ruler. So there are twice as many hydrogen ions as before. This small table turns a difference of two pH values into a factor:

| Difference in pH | 0.01 | 0.10 | 0.30 | 0.48 | 0.70 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Factor in $[\ce{H+}]$ | 1.02 | 1.26 | 2.0 | 3.0 | 5.0 | 10 | 100 | 1000 |

You need to learn only two of its columns, 0.30 and 1. The others follow from them, or nearly so.

The letter p has a job of its own. It means "take the logarithm and turn the sign". An acid has a constant $K_\mathrm{a}$, which tells how readily it gives its hydrogen ion away, and $\mathrm{p}K_\mathrm{a}$ is $-\log_{10} K_\mathrm{a}$. The table holds here as well. If one acid has a $\mathrm{p}K_\mathrm{a}$ that is lower by 0.30, its $K_\mathrm{a}$ is twice as large. Volume P2, Chapter 8, tells what follows from that.

Now you have what you need for the cross that you drew at the start of the chapter.

::: example ex:lgs-mix (Where is your cross?)
Equal volumes of a solution of pH 3 and one of pH 5 are mixed. What is the pH? On paper, take one litre of each. The rule about logarithms of sums, or rather the lack of it, says: go back to the ions, add there, and return.

*Count the ions.*
$$ n_1 = \qty{1e-3}{mol/L} \times \qty{1}{L} = \qty{1.00e-3}{mol}, \qquad n_2 = \qty{1e-5}{mol/L} \times \qty{1}{L} = \qty{0.01e-3}{mol}. $$

*Add them.* In the two litres there are $\qty{1.01e-3}{mol}$. So the concentration is
$$ [\ce{H+}] = \frac{\qty{1.01e-3}{mol}}{\qty{2}{L}} = \qty{5.05e-4}{mol/L}. $$

*Return.* $\mathrm{pH} = -\log_{10}(5.05\times10^{-4}) = 3.30$.

*Does it make sense?* On your line of 4 cm the mixture is at 0.6 cm, close to the left end. The second solution has brought almost no ions, only 1 for each 100 of the first. It has brought water. The ions of the first solution now have twice the space, so their concentration is half, and the pH rises by 0.30. @fig:lgs-mix-3-and-5 shows it.
:::

::: figure fig:lgs-mix-3-and-5 {fig=f1-02-mix-3-and-5 width=1}
Before and after the mixing. Each dot stands for $\qty{1e-5}{mol}$ of hydrogen ions: 100 dots in the first litre, one dot in the second, 101 in the two litres together. Pure water would have done nearly the same as the solution of pH 5.
:::

If your cross was in the middle, at 4, you are in good company. The middle of two pH values is the middle of two *lengths* on the ruler. The ions do not know the ruler. They are counted, and to mix is to add. To get pH 4 out of one litre of pH 3 you would need ten litres of the solution of pH 5.

Is it always like this, or only for 3 and 5? The next lines answer it for any two solutions, as long as the ions are only shared out over the new volume.

::: derivation der:lgs-mixture (The pH of an equal mixture)
Equal volumes of two solutions are mixed. Call the smaller pH $\mathrm{pH}_1$ and the larger one $\mathrm{pH}_2$. Divided by the reference, the two concentrations are $x = 10^{-\mathrm{pH}_1}$ and $y = 10^{-\mathrm{pH}_2}$, and $x$ is the larger one.

1. Each litre of the mixture holds half a litre of each solution. So its concentration is $(x + y)/2$.
2. The second solution brings some ions, but fewer than the first. So $(x + y)/2$ is more than $x/2$ and less than $x$. Half the concentration is a pH that is higher by $\log_{10} 2 = 0.30$. The pH of the mixture lies between $\mathrm{pH}_1$ and $\mathrm{pH}_1 + 0.30$.
3. The middle of the two pH values, $(\mathrm{pH}_1 + \mathrm{pH}_2)/2$, belongs to the concentration $\sqrt{xy}$, because a mean of logarithms is the logarithm of a root of a product. The mixture has more than that:
$$ \frac{x + y}{2} - \sqrt{xy} = \frac{\left(\sqrt{x} - \sqrt{y}\right)^2}{2} > 0. $$
So its pH is below the middle.
:::

::: lean der:lgs-mixture
**A computer checked this.** Lean checked that the pH of an equal mixture lies above the smaller pH, by less than $\log_{10} 2$, and below the middle of the two, for any two different pH values. One thing went in as it is: the hydrogen ions are only shared out, and none is made or used up. For strong acids in water this is a good assumption. In a buffer, or when an acid meets a base, the ions react, and the statement says nothing.
:::

## A small step is a percentage {#sec:lgs-small}

Suppose a pH meter is right to 0.02, and it shows 4.26. Then the pH is somewhere from 4.24 to 4.28. How well do you know the concentration?

::: derivation der:lgs-small (What a step of 0.01 means) {lean="none: a table of powers of ten"}
Two solutions differ by 0.01 in pH. By @eq:lgs-difference the factor between their concentrations is
$$ 10^{\qty{0.01}{}} = \qty{1.0233}{}. $$
The larger one is 2.33 % above the smaller one. For larger steps do the same:

| Step in pH | Factor | More hydrogen ions | 230 % times the step |
| --- | --- | --- | --- |
| 0.01 | 1.0233 | 2.33 % | 2.3 % |
| 0.02 | 1.0471 | 4.71 % | 4.6 % |
| 0.04 | 1.0965 | 9.65 % | 9.2 % |
| 0.10 | 1.2589 | 25.89 % | 23 % |
| 0.30 | 1.9953 | 99.53 % | 69 % |

Look at the last two columns. For small steps, the percentage is about 230 times the step. Double the step, and the percentage doubles. For 0.10 this rule of thumb is already a little off, and for 0.30 it is wrong. So use it below 0.05, and use the power of ten for the rest.
:::

Where does the 230 come from? For now it is only something that we see in the table. The next section, @sec:the-number-e, finds the reason.

::: example ex:lgs-meter (What a reading is worth)
The meter shows 4.26 and is right to 0.02. The best value is
$$ [\ce{H+}] = 10^{-\qty{4.26}{}}\ \mathrm{mol/L} = \qty{5.5e-5}{mol/L}. $$
At 4.28 it would be $\qty{5.2e-5}{mol/L}$, and at 4.24 it would be $\qty{5.8e-5}{mol/L}$. So the concentration is known to about 5 %, in agreement with the table.

That is why the result has two digits, 5.5, and not three. In a pH, the number before the point gives only the power of ten. The digits *after* the point carry the measurement. A pH with two decimals is worth a concentration with two digits.
:::

@fig:lgs-ph-error draws the same for an uncertainty of 0.10, because 0.02 is too thin to see. Compare the heights of the two bands, and then compare each height with its own place.

::: figure fig:lgs-ph-error {fig=f1-02-ph-error width=1}
The same uncertainty, 0.10 in pH, at two places. Along the axis of pH the two bands have the same width. Along the axis of concentration the first band is ten times as wide as the second. But both have the same share of their own value.
:::

::: pitfall pit:lgs-percent (Do not take a percentage of a pH)
0.02 out of 4.26 is 0.5 %, and that sounds like a fine measurement. But the number means nothing. With another reference the same reading would be 1.26, and the same error would be 1.6 %. The pH is a place on a ruler, and its zero was chosen by people. Give the uncertainty of a pH as a step, 0.02. Give the uncertainty of the *concentration* in per cent.
:::

## Light through a coloured glass {#sec:lgs-light}

One more quantity of the laboratory is a logarithm in disguise. Hold a piece of grey glass before a lamp. Suppose it lets one tenth of the light through. What do two such pieces do, one behind the other? The second one gets a tenth, and it lets a tenth of that through. One hundredth is left. After three glasses it is a thousandth, as in @fig:lgs-absorbance.

::: figure fig:lgs-absorbance {fig=f1-02-absorbance width=1}
Three equal glasses, one behind the other. Each lets a tenth of the light through that reaches it. The light is multiplied, and the absorbance is added.
:::

The fractions multiply, so their logarithms add. Chemists use this. When light with the intensity $I_0$ goes in and $I$ comes out, the [absorbance]{.idx} is

$$ A = \log_{10}\frac{I_0}{I}. $$ {#eq:lgs-absorbance}

Divided by what? This time the reference is not agreed upon. It is measured: the light that went in. Because $I_0$ stands above the line, $A$ is positive, and no minus sign is needed.

::: example ex:lgs-filter (Absorbance 1, 2 and 3)
One glass lets a tenth through. Then $I_0/I = 10$, and $A = 1$. Two glasses have $A = 1 + 1 = 2$ and let 1 % through. Three have $1 + 1 + 1 = 3$ and let 0.1 % through.

A thin glass has $A = 0.30$. Then $I_0/I = 10^{0.30} = 2.0$, and half of the light gets through. Put it behind the first glass. The absorbance is $1 + 0.30 = 1.30$, and $10^{-1.30} = 0.050$. So 5 % of the light is left. That is half of a tenth, as it must be.
:::

A coloured solution in a tube does the same as the glass. Twice the depth is like two glasses, and so is twice the concentration. That is why chemists find a concentration from the absorbance and not from the light. The absorbance grows in step with the concentration, and the light does not. P2, Chapter 2, has the measurement.

## Every 5.7 kilojoules a factor of ten {#sec:lgs-energy}

How far does a reaction go? The equilibrium constant $K$ says it: a large $K$ means that nearly all of the starting substances turn into products. Chemists get $K$ from an energy, the standard Gibbs energy of the reaction, $\Delta_\mathrm{r}G^\circ$. Volume P2, Chapter 5, tells where the law between them comes from. At 25 °C it reads

$$ \Delta_\mathrm{r}G^\circ = -\qty{5.708}{kJ/mol} \times \log_{10} K. $$ {#eq:lgs-gibbs}

Do not ask yet where 5.708 comes from. Read the formula as a ruler. If $K$ gets ten times as large, $\log_{10} K$ rises by 1, and the energy falls by 5.708 kJ/mol. Energies *add*, and constants *multiply*. @fig:lgs-k-and-energy puts the two rulers side by side.

::: figure fig:lgs-k-and-energy {fig=f1-02-k-and-energy width=1}
The energy of a reaction and its equilibrium constant at 25 °C. The upper ruler has equal steps of energy, and the lower one has equal factors. At zero energy $K$ is 1.
:::

::: example ex:lgs-gibbs (From an energy to a constant)
<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
A reaction has $\Delta_\mathrm{r}G^\circ = \qty{-20}{kJ/mol}$ at 25 °C. How large is $K$? From @eq:lgs-gibbs
<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
$$ \log_{10} K = \frac{\qty{20}{kJ/mol}}{\qty{5.708}{kJ/mol}} = \qty{3.504}{}, \qquad K = 10^{\qty{3.504}{}} = \qty{3.2}{}\times10^{3}. $$

<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
Now double the energy, to $\qty{-40}{kJ/mol}$. The logarithm doubles to 7.008, and $K = 1.0\times10^{7}$. That is not twice the first constant. It is its *square*, by @eq:lgs-power.

*A look at the size of an error.* Suppose the energy is wrong by 1 kJ/mol. That is only a twentieth of it. But $1/5.708 = 0.175$, and $10^{0.175} = 1.50$. The constant is wrong by half of its value.
:::

$K$ has no unit here. It is made of concentrations, and each of them was divided by its reference before it went in, as in the pH.

::: check chk:the-logarithm-of-a-quantity
1. A solution has 3.0 mmol/L of hydrogen ions. A student types $-\log_{10} 3.0$ and gets a pH of $-0.48$. What went wrong, and what is the pH?
2. Acid A has a $\mathrm{p}K_\mathrm{a}$ of 4.8, and acid B has 2.8. Which one has the larger $K_\mathrm{a}$, and how many times as large is it?
3. One litre of a solution of pH 2.00 is mixed with one litre of pure water. What is the pH now? And with nine litres of water in place of one?
4. A coloured glass lets 20 % of the light through. What is its absorbance? What do two of them let through, and what is their absorbance together?
5. A reaction has $K = 1000$ at 25 °C. What is $\Delta_\mathrm{r}G^\circ$?
:::

Two numbers in this section came without a reason: the 230 in the rule for small steps and the 5.708 in the law of the energy. They have the same origin. Both come up because we count in steps of ten, and nature has no reason to do so. Is there a base that fits better?
