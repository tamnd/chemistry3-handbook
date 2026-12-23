---
title: Problems
---

You need $R = \qty{8.314}{J/(K mol)}$, $RT = \qty{2.479}{kJ/mol}$ at 25 °C and $\qty{8.314}{kJ/mol}$ at 1000 K. Before you compute, say on which side of the middle the lowest point must lie. All reactions here take place on paper.

## Short ones {#sec:ext-short-ones}

::: exercise exr:ext-three-constants {level=1 kind=computation}
At 25 °C three reactions of gases have these $\Delta G^\circ$: $\ce{N2O4 <=> 2NO2}$ with +4.73 kJ/mol, $\ce{CO + H2O <=> CO2 + H2}$ with −28.64 kJ/mol, and $\ce{N2 + O2 <=> 2NO}$ with +173 kJ/mol. Compute $K$ for each. For the third your calculator may refuse to help. How do you get the power of ten all the same?
:::

::: exercise exr:ext-which-valley {level=1 kind=data}
@fig:ext-problem-which-valley shows four curves for reactions A ⇌ B at 25 °C. The constants, in mixed order, are 0.20, 0.55, 1.8 and 5.0. Which constant belongs to which curve? You can do it without a calculator.
:::

::: figure fig:ext-problem-which-valley {fig=p3-12-problem-which-valley width=1}
For @exr:ext-which-valley. Four reactions A ⇌ B, one mole in all, each curve counted from pure A.
:::

::: exercise exr:ext-salt-in-three-rooms {level=1 kind=context}
Blue copper sulfate, $\ce{CuSO4*5H2O}$, stands open for months in three rooms at 25 °C. The humidity is 50, 25 and 10 percent. The salts with five and with three waters are in balance at 33 percent, and those with three and with one at 22 percent. The last water goes at 0.04 percent. Which salt do you find in each room in the end? Which word in the question carries the risk of a wrong answer?
:::

## Two ideas in each {#sec:ext-two-ideas}

::: exercise exr:ext-ammonia-error {level=2 kind=data}
For ammonia gas at 298.15 K the JANAF tables give $\Delta_\mathrm{f}G^\circ = \qty{-16.367}{kJ/mol}$ [@janaf1998]. The committee CODATA puts the uncertainty of its heat of formation at ±0.35 kJ/mol [@cox1989], and we take this for the Gibbs energy too. Compute $K$ for $\ce{N2 + 3H2 <=> 2NH3}$, and between which two values it lies. How many digits of $K$ would you print?
:::

::: exercise exr:ext-valley-to-table {level=2 kind=data views=true}
@fig:ext-problem-valley-to-table is the valley of $\ce{N2O4 <=> 2NO2}$ for one mole of $\ce{N2O4}$ at 25 °C and a constant pressure of 1 bar. Read the lowest point. Turn the picture into a table with the amount, the mole fraction and the partial pressure of both gases there. Compute $K$ from your table. The right end of the curve gives you a second value for $K$. Do they agree within your reading?
:::

::: figure fig:ext-problem-valley-to-table {fig=p3-12-problem-valley-to-table width=1}
For @exr:ext-valley-to-table. The Gibbs energy of the mixture that forms from one mole of $\ce{N2O4}$, counted from the pure gas.
:::

::: exercise exr:ext-one-in-a-glass {level=2 kind=estimation}
A reaction A ⇌ B has $K = 10^{-30}$. A glass holds 0.01 mol of A. How many molecules of B are there at balance? What can such a number mean? Now take $\ce{N2 + O2 <=> 2NO}$ with $K = 5 \times 10^{-31}$ and estimate the number of NO molecules at balance in one cubic metre of air at 25 °C. Why are the two answers so far apart?
:::

::: exercise exr:ext-three-books {level=2 kind=derivation}
Three books give the constant of the ammonia reaction at 25 °C as $5.4 \times 10^{5}$, 737 and $1.36 \times 10^{-3}$. None of them has a misprint. First show that an equation multiplied by a number $m$ has the constant $K^m$. Use it to find the equation of each book. Which of the three numbers tells you, without its equation, whether ammonia is favoured?
:::

::: exercise exr:ext-copper-at-1200 {level=2 kind=computation}
For $\ce{4Cu + O2 -> 2Cu2O}$ a table has $\Delta G^\circ$ of −249.8 kJ/mol at 600 K and −191.0 kJ/mol at 1000 K [@robie1995]. Put a straight line through both and compute the oxygen pressure over the oxide at 1200 K. The table itself has −162.4 kJ/mol there. How large is the error in the pressure from your line, in percent? Is copper at 1200 K safe from oxygen in a vacuum of $10^{-7}$ bar?
:::

::: exercise exr:ext-two-starts {level=2 kind=derivation}
A reaction of ideal gases has the constant $K_p$ with 1 bar as the standard state and $K_c$ with 1 mol/L. Let $\Delta\nu$ be the sum of all $\nu_\mathrm{B}$. Derive $K_c = K_p\,(p^\circ/c^\circ RT)^{\Delta\nu}$. Compute $K_c$ and its $\Delta G^\circ$ for the ammonia reaction at 25 °C with $K_p = 5.43 \times 10^5$. Then show in one line that $\Delta G$ of a given mixture is the same in both ways of counting.
:::

::: exercise exr:ext-jar-with-salt {level=2 kind=context}
A tight jar of one litre is at 25 °C, and its air is dry. In thought, 1.00 g of blue copper sulfate with five waters (249.7 g/mol) goes in. Take the humidities of @exr:ext-salt-in-three-rooms, and 0.0313 bar for full air. Which humidity does the jar reach, and which share of the salt has changed? Now take 0.020 g of salt. @fig:ext-problem-wet-salt shows how the humidity over the salt depends on the water that it still has. Where does the small portion end?
:::

::: figure fig:ext-problem-wet-salt {fig=p3-12-problem-wet-salt width=1}
For @exr:ext-jar-with-salt. The humidity over copper sulfate at 25 °C, against the water that is left for one $\ce{CuSO4}$. Each step belongs to two salts that are there together.
:::

## Hard ones {#sec:ext-hard-ones}

::: exercise exr:ext-two-paths {level=3 kind=computation}
Methane and steam come from $\ce{CO}$ and hydrogen: $\ce{CO + 3H2 <=> CH4 + H2O}$. Find $K$ at 1000 K by two paths. *Path 1:* add Gibbs energies. You need $\Delta G^\circ = \qty{+19.492}{kJ/mol}$ for $\ce{C + 2H2 <=> CH4}$ and −7.685 kJ/mol for $\ce{C + H2O <=> CO + H2}$. *Path 2:* imagine a gas that is in balance with solid carbon through both reactions, and combine the two quotients. In path 2 carbon was there. Does your $K$ hold in a vessel without any carbon? Which path would you show to somebody who doubts it?
:::

::: exercise exr:ext-one-lowest-point {level=3 kind=derivation}
Show that $G_\mathrm{sys}$ of *any* single reaction of ideal gases at constant $T$ and $p$ has one lowest point. Start from @eq:ext-slope with $p_\mathrm{B} = p\,n_\mathrm{B}/n$, and derive
$$ \frac{\mathrm{d}\,\Delta G}{\mathrm{d}\xi} = RT\left(\sum_\mathrm{B}\frac{\nu_\mathrm{B}^2}{n_\mathrm{B}} - \frac{(\Delta\nu)^2}{n}\right), \qquad \Delta\nu = \sum_\mathrm{B}\nu_\mathrm{B}. $$
Then show that the bracket is positive at each point inside the road.
:::

::: exercise exr:ext-steam-at-1200 {level=3 kind=computation}
Repeat @ex:ext-steam-on-carbon for 1200 K, where $\Delta G^\circ_1 = \qty{-36.394}{kJ/mol}$ and $\Delta G^\circ_2 = \qty{+3.146}{kJ/mol}$. Find the gas to three digits. For a works, $\ce{CO2}$ in this gas is a loss. What did 200 K more bring, and what does the lowest temperature of such a works depend on, if not on this sum?
:::

::: exercise exr:ext-impossible {level=3 kind=context}
**Be the judge.** A report says: "Our substance A has an isomer B. Computation gives $\Delta G^\circ = \qty{+12}{kJ/mol}$ for A → B at 25 °C, so the formation of B is thermodynamically impossible. The new signal, which stays at 0.8 percent of the total whatever we do, must therefore come from an impurity." Which step of this argument is wrong? What does 0.8 percent suggest? Does it show that the signal is B? Name one experiment that would tell you more.
:::

::: exercise exr:ext-k-to-valleys {level=3 kind=data views=true}
@fig:ext-k-from-table has $K$ of the water-gas reaction as a curve. Read it at 600, 1000 and 1400 K. Turn it back into three valleys: for one mole of $\ce{CO}$ and one mole of steam at 1 bar, compute the left end (the gases mixed), the right end and the lowest point. Count all of them from the unmixed $\ce{CO}$ and steam at that temperature, and sketch the three curves. In which direction does the lowest point move with the temperature? What makes the valley at 1400 K the lowest of the three, although $K$ is the smallest there?
:::

::: exercise exr:ext-ten-percent {level=3 kind=data}
You need $K$ of the water-gas reaction within 10 percent, at 298 K and at 1000 K. How well must you know $\Delta G^\circ$ at each? The heat of formation of $\ce{CO}$ is uncertain by 0.17 kJ/mol, that of $\ce{CO2}$ by 0.13 and that of steam by 0.04 [@cox1989]. At which of the two temperatures do these tables satisfy you? Now you may improve one of the three values. Which one do you choose, and how far down does it bring the total?
:::
