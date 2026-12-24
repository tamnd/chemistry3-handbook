---
title: K from the table
---

So far we found the lowest point anew for each start: once for pure A, once for one mole of $\ce{CO}$ with one mole of steam. What about two moles of steam? Or some hydrogen from the beginning? It would be a waste of paper to draw a new valley each time. There is one number that serves them all, and you know its letter.

## Four lines {#sec:ext-table}

We want one formula for gases, solutions and solids. Chapter 7 gave three forms for $\mu_\mathrm{B}$, and all of them read $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln a_\mathrm{B}$. The pure number $a_\mathrm{B}$ is the *activity*. For an ideal gas it is $p_\mathrm{B}/p^\circ$ with $p^\circ = \qty{1}{bar}$. In a thin solution it is $c_\mathrm{B}/c^\circ$ with $c^\circ = \qty{1}{mol/L}$. For a pure liquid or a pure solid it is 1. Chapter 10 treats the cases that are not ideal, and the formula stays.

The start $\mu^\circ_\mathrm{B}$ belongs to the *standard state*, in which the activity is 1. This is the pure substance at 1 bar, or a dissolved one at 1 mol/L that still behaves as in a thin solution.

::: derivation der:ext-k-from-g (The rule that joins the table to the mixture) {lean="none: P2 has the check of the algebra, here only the potentials are new"}
*Line 1.* The slope is the sum of the prices, @eq:ext-slope. Put the formula for $\mu_\mathrm{B}$ in:
$$ \Delta G = \sum_\mathrm{B}\nu_\mathrm{B}\,\bigl(\mu^\circ_\mathrm{B} + RT\ln a_\mathrm{B}\bigr) = \sum_\mathrm{B}\nu_\mathrm{B}\,\mu^\circ_\mathrm{B} + RT\sum_\mathrm{B}\nu_\mathrm{B}\ln a_\mathrm{B}. $$

*Line 2.* The first sum contains only starts. It does not depend on the mixture. We call it $\Delta G^\circ$:
$$ \Delta G^\circ = \sum_\mathrm{B}\nu_\mathrm{B}\,\mu^\circ_\mathrm{B}. $$ {#eq:ext-standard}
In the second sum a factor before a logarithm becomes a power inside it, and a sum of logarithms becomes the logarithm of a product:
$$ \sum_\mathrm{B}\nu_\mathrm{B}\ln a_\mathrm{B} = \ln\prod_\mathrm{B} a_\mathrm{B}^{\nu_\mathrm{B}} = \ln Q_\mathrm{r}. $$

*Line 3.* So for each mixture
$$ \Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}. $$ {#eq:ext-quotient}

*Line 4.* The slope of $G_\mathrm{sys}$ at any point of the road is $\Delta G$. At the lowest point it is zero, and there $Q_\mathrm{r}$ has the value $K$. Put both into line 3:
$$ 0 = \Delta G^\circ + RT\ln K, \qquad \Delta G^\circ = -RT\ln K. $$ {#eq:ext-rule}
:::

@fig:ext-proof-in-four-lines has the four lines once more, each with its reason.

::: figure fig:ext-proof-in-four-lines {fig=p3-12-proof-in-four-lines width=1}
The proof as a ladder. On the left what each line says, on the right the reason for the step.
:::

Look at what went in. The closed system at constant temperature and pressure gave the slope. The logarithm of Chapter 7 gave the form of $Q_\mathrm{r}$. Nothing else was needed, and nothing about how fast or by which way the molecules react.

And look at what came out. The left side of @eq:ext-rule belongs to a table: pure substances in their standard states, which no mixture in the world has to be in. The right side belongs to a mixture in balance, in which nothing has to be pure. The two sides describe different states of matter, and that is why the equation is worth so much. It is *not* the statement "$\Delta G$ is $-RT\ln K$ at balance". At balance $\Delta G$ is zero.

Since $\Delta G^\circ$ contains only the starts, it depends on the temperature and on nothing else. So does $K$. Two moles of steam, or some hydrogen at the start: such mixtures stop at different points with one and the same $K$.

## Where is Q and where is K? {#sec:ext-q-and-k}

Put the two equations together, and $\Delta G^\circ$ drops out:
$$ \Delta G = RT\ln\frac{Q_\mathrm{r}}{K}. $$ {#eq:ext-q-over-k}
On a line with $\ln Q_\mathrm{r}$ the distance to $\ln K$, times $RT$, is the slope of the ground (@fig:ext-q-and-k). Left of $K$ the reaction goes to the right, and right of it to the left.

::: figure fig:ext-q-and-k {fig=p3-12-q-and-k-on-one-line width=1}
Three mixtures of the water-gas reaction at 1000 K on one axis. The distance to $K$ gives direction and size of $\Delta G$.
:::

@ex:ext-which-way asked about 0.1, 0.1, 0.4 and 0.4 bar. Now it takes one line: $Q_\mathrm{r} = 0.4^2/0.1^2 = 16$, with $K = 1.44$, so $\Delta G = 8.314 \times \ln(16/1.44) = \qty{+20.0}{kJ/mol}$.

## The water-gas reaction from 298 to 1500 K {#sec:ext-k-water-gas}

The JANAF tables list $\Delta_\mathrm{f}G^\circ$ for each substance in steps of 100 K. So we can compute $K$ at temperatures where nobody would like to stand beside the vessel.

::: example ex:ext-k-from-table (K at two temperatures)
The reaction is $\ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}$, with the four gases as the system. What is $K$ at 298.15 K and at 1000 K?

At 298.15 K the tables have −137.163 for $\ce{CO}$, −228.582 for steam and −394.389 kJ/mol for $\ce{CO2}$ [@janaf1998]:
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \Delta G^\circ = -\qty{394.389}{} + 0 - (\qty{-137.163}{} - \qty{228.582}{}) = \qty{-28.644}{kJ/mol}, $$
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln K = \frac{\qty{28.644}{}}{\qty{2.479}{}} = \qty{11.55}{}, \qquad K = \qty{1.04}{} \times 10^5. $$
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
At 1000 K we had $\Delta G^\circ = \qty{-3.021}{kJ/mol}$, so
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln K = \frac{\qty{3.021}{}}{\qty{8.314}{}} = \qty{0.3634}{}, \qquad K = \qty{1.44}{}. $$

*Second way.* The tables also print the logarithm of the constant of formation for each substance, $\log_{10}K_\mathrm{f}$. At 1000 K they have 10.461, 10.060 and 20.679. Logarithms of constants add as Gibbs energies do: $20.679 - 10.461 - 10.060 = 0.158$, and $10^{0.158} = 1.44$.
:::

The same sum for the other rows of the tables gives @fig:ext-k-from-table.

::: figure fig:ext-k-from-table {fig=p3-12-k-from-table width=1 interactive=k-from-table}
The water-gas reaction between 298 and 1500 K. Left $\Delta G^\circ$, in the middle $K$ on a scale with factors of ten, right the mixture that one mole of each gas gives. Computed from the JANAF tables.
:::

From 298 to 1500 K the constant falls from a hundred thousand to 0.39. Near 1097 K it passes through 1. That is the temperature at which $\Delta G^\circ$ changes its sign, and *nothing special happens there*. The mixture from one mole of each goes smoothly from 54.5 percent at 1000 K to 49.9 percent at 1100 K. A sign of $\Delta G^\circ$ is not a switch. Chapter 13 asks why the constant falls.

## How much is a kilojoule? {#sec:ext-factor}

In @eq:ext-rule the energy stands in an exponent. So a *sum* in energy is a *factor* in $K$:
$$ K_\text{new} = K_\text{old}\;\mathrm{e}^{-\delta/(RT)}, $$ {#eq:ext-factor}
if $\Delta G^\circ$ grows by $\delta$. At 25 °C, 5.71 kJ/mol make a factor of ten. At 1000 K it takes 19.1 kJ/mol. The same energy counts for less in a hot place (@fig:ext-energy-as-a-factor).

::: figure fig:ext-energy-as-a-factor {fig=p3-12-energy-as-a-factor width=1}
From an energy to a factor in $K$, at three temperatures. One weak bond between two molecules, about 20 kJ/mol, is worth a factor of 3000 at 25 °C.
:::

Now turn the sentence around, because it has a hard side. No table is exact. If $\Delta G^\circ$ is wrong by 1 kJ/mol, $K$ is wrong by the factor $\mathrm{e}^{1/2.479} = 1.50$ at 25 °C. An error of 5.7 kJ/mol, one percent of a large formation energy, gives ten times too much or too little.

How good is our $K$? The largest doubts come from the heats of formation. The committee CODATA gives ±0.17 kJ/mol for $\ce{CO}$, ±0.13 for $\ce{CO2}$ and ±0.04 for steam [@cox1989]. Suppose that these errors are independent. Then their squares add (Volume F3):
$$ \delta = \sqrt{\qty{0.17}{}^2 + \qty{0.13}{}^2 + \qty{0.04}{}^2} = \qty{0.22}{kJ/mol}. $$
At 298 K this is a factor of $\mathrm{e}^{0.22/2.479} = 1.09$, so 9 percent in $K$. At 1000 K it is 2.6 percent. The entropies add a little more, and we leave them out. So we may write $K(\qty{1000}{K}) = 1.44 \pm 0.04$, and the digits 1.438 that a calculator shows promise too much. @fig:ext-error-becomes-factor draws the band for a larger error, 1 kJ/mol.

::: figure fig:ext-error-becomes-factor {fig=p3-12-error-becomes-factor width=1}
What an error of 1 kJ/mol in $\Delta G^\circ$ does to the constant of the water-gas reaction. On this scale the band gets narrower when the gas gets hotter.
:::

There is comfort in the mixture. From one mole of each, the share is $\sqrt{K}/(1+\sqrt{K})$. For $K = 1.40$ and $K = 1.48$ this gives 54.2 and 54.9 percent. The works manager would not notice the difference.

## Two tables, 53 years apart {#sec:ext-two-tables}

Can we test the number? A second table is not an experiment, but it is a second opinion. In 1945 Donald Wagman and four co-authors at the National Bureau of Standards computed the same constant from the heats, entropies and spectra that were known then [@wagman1945]. At 1000 K they have 1.374, and the JANAF tables of 1998 give 1.438. @fig:ext-water-gas-two-tables compares them at all temperatures.

::: figure fig:ext-water-gas-two-tables {fig=p3-12-water-gas-two-tables width=1}
The constant of the water-gas reaction from the paper of 1945 (dots) and from the tables of 1998 (line). Above both constants, below the newer divided by the older. The dot at 500 K stands out. The open circle is the value from another table of the same paper. Both columns are computed from measured heats and spectra. None of the points is a gas that somebody let react and then analysed.
:::

The new values are larger by about 5 percent. In energy this is 0.38 kJ/mol at 1000 K, and that is more than the 0.22 from above. Where did it come from? Compare the constants of formation, substance by substance. Those for steam and $\ce{CO2}$ have hardly moved. The whole change sits in $\ce{CO}$, and it is the same 0.02 in $\log_{10}K_\mathrm{f}$ at every temperature. A step in $\log K$ that does not depend on the temperature is a step in the entropy. Here it is 0.02 × 2.303 × 8.314, about 0.4 J/(K mol), and the whole entropy of $\ce{CO}$ is near 198 J/(K mol). So one small new value for the entropy of one gas moved the whole curve. Say which table you used, and never take one number from one table and the next from another.

One dot does not fit. At 500 K the newer constant is larger by 9 percent, and at 400 and 600 K by 5. A constant that follows from smooth heats and entropies cannot make such a jump. Who is wrong? The paper answers this itself, because it prints the same information twice. Its Table 11 has $\log_{10}K = 2.10025$ for the reaction at 500 K, so $K = 126.0$. Its Table 8 has the constants of formation, and from them we get
$$ \qty{41.25820}{} - \qty{16.25283}{} - \qty{22.88551}{} = \qty{2.11986}{}, \qquad K = \qty{131.8}{}. $$
With 131.8 the ratio is 1.045, as at all other temperatures. So the slip is in one row of Table 11, and it has nothing to do with chemistry. We know of no correction by the authors. In @lab:ext-water-gas you can find the row yourself. One wrong number among fourteen shows up as soon as you plot a ratio, and hardly ever when you read the column.

We looked for constants that somebody *measured* with this reaction, in a source that everybody can open. We found none that we could read, so the figure has none.

## One reaction, three equations {#sec:ext-half}

A last trap. A colleague writes the reaction as
$$ \ce{1/2 CO + 1/2 H2O <=> 1/2 CO2 + 1/2 H2}. $$
The gas in the vessel does not care how we write it. But all $\nu_\mathrm{B}$ are now half as large, and so $\Delta G^\circ$ is half as large, and $K$ is the square root. @fig:ext-half-equation has the three versions.

::: figure fig:ext-half-equation {fig=p3-12-half-equation-half-power width=1}
One mixture at 1000 K, three ways to write the reaction, three constants. The mixture at the bottom of the valley is the same in all rows.
:::

A constant without its equation is like a price without a currency. And if you find two values of $K$ for one reaction in two books, look first whether one is the square or the inverse of the other.

::: check chk:k-from-the-table
1. @fig:ext-check-factor shows $\ln K$ of two reactions at 25 °C on one axis. By how much do their $\Delta G^\circ$ differ?
2. At balance, which of these is zero: $\Delta G$, $\Delta G^\circ$, $\ln Q_\mathrm{r}$, $\ln(Q_\mathrm{r}/K)$?
3. For $\ce{CO2 + H2 <=> CO + H2O}$ at 1000 K, what are $\Delta G^\circ$ and $K$?
4. At 1100 K, $\Delta G^\circ$ of the water-gas reaction is +0.11 kJ/mol. Someone concludes that $\ce{CO}$ and steam do not react above 1097 K. What do you answer?
:::

::: figure fig:ext-check-factor {fig=p3-12-check-factor width=0.85}
For question 1. Two reactions at 25 °C on one axis.
:::
