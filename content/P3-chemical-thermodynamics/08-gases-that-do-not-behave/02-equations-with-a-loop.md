---
title: Equations with a Loop
---

Van der Waals had a formula with two repairs: molecules need room, and they pull each other. You know it from P1. There it had to give one pressure for one volume. Now we ask for much more. We want the dome.

## One litre, four answers {#sec:fug-one-litre}

::: example ex:fug-one-mole-one-litre (One mole of carbon dioxide in one litre)
At $T = \qty{298}{K}$ one mole of carbon dioxide has $V_\mathrm{m} = \qty{1.000}{L/mol}$. What does the gauge show? The ideal gas gives
$$ \frac{\const[4]{R} \times T}{V_\mathrm{m}} = \qty{24.78}{bar}. $$
Van der Waals with $a = \qty{3.66}{L^2 bar/mol^2}$ and $b = \qty{0.0428}{L/mol}$ gives
$$ \frac{\const[4]{R} \times T}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2} = \qty{22.2}{bar}. $$
The size lifts the pressure by 1.1 bar, and the pull takes 3.7 bar off. The tables have 21.9 bar [@nistgas2026]. The new equation is wrong by one percent, and the old one by thirteen.
:::

The fourth answer comes later in this section, from an equation of 1976. It is 21.6 bar.

So at one litre all is well. Now make the volume small and the gas cold.

## Cool the equation down {#sec:fug-loops}

@fig:fug-loops shows what @eq:gas-van-der-waals does at five temperatures. The hot lines look like those of Andrews at 48 °C. The cold ones do something that no gas in a tube has ever done. They go down, up, and down again.

::: figure fig:fug-loops {fig=p3-08-van-der-waals-loops width=1}
The equation of van der Waals with the constants of carbon dioxide. Below the critical temperature each line has a loop. On the dashed parts the pressure would rise when the gas gets more room.
:::

Is the equation broken? Look at the good part first. The loop is there only below one temperature. Above it the lines fall all the way. So the equation knows that there is a critical point, though nobody told it.

And there is algebra in it. Multiply @eq:gas-van-der-waals by $(V_\mathrm{m} - b)V_\mathrm{m}^2$ and sort by powers. You get a cubic equation in the volume:
$$ pV_\mathrm{m}^3 - (pb + RT)\,V_\mathrm{m}^2 + aV_\mathrm{m} - ab = 0. $$ {#eq:fug-cubic}
A cubic equation has one real root or three. @fig:fug-roots shows both cases. Where a level of pressure cuts the loop, there are three volumes for one pressure. The smallest one is near the liquid, the largest one is the gas. And the one in the middle?

::: figure fig:fug-roots {fig=p3-08-three-roots width=1}
One pressure and its volumes. The level at 0.60 of the critical pressure cuts the cold line three times and the hot line once.
:::

## The place where the loop closes {#sec:fug-critical-constants}

The dome ends where the loop shrinks to nothing. Can we compute the point?

::: derivation der:fug-critical-constants (The critical point of van der Waals)
A loop has a lowest point and a highest point, and at both of them the line runs level. When the temperature rises, the two move together. At $T_\mathrm{c}$ they meet. There the line is level, and it does not bend either, because a moment earlier it bent one way at the low point and the other way at the high point. So we ask for two things at once:
$$ \left(\frac{\partial p}{\partial V_\mathrm{m}}\right)_T = -\frac{RT}{(V_\mathrm{m}-b)^2} + \frac{2a}{V_\mathrm{m}^3} = 0, \qquad \left(\frac{\partial^2 p}{\partial V_\mathrm{m}^2}\right)_T = \frac{2RT}{(V_\mathrm{m}-b)^3} - \frac{6a}{V_\mathrm{m}^4} = 0. $$
Move the terms with $a$ to the other side and divide the second line by 2:
$$ \frac{RT}{(V_\mathrm{m}-b)^2} = \frac{2a}{V_\mathrm{m}^3}, \qquad \frac{RT}{(V_\mathrm{m}-b)^3} = \frac{3a}{V_\mathrm{m}^4}. $$
Now divide the first equation by the second one. $RT$ and $a$ drop out:
$$ V_\mathrm{m} - b = \tfrac{2}{3}V_\mathrm{m}, \qquad\text{so}\qquad V_\mathrm{c} = 3b. $$
Put this into the first equation. On the left is $RT_\mathrm{c}/(4b^2)$ and on the right $2a/(27b^3)$, so
$$ RT_\mathrm{c} = \frac{8a}{27b}. $$
And the pressure follows from the equation of state:
$$ p_\mathrm{c} = \frac{8a}{27b \times 2b} - \frac{a}{9b^2} = \frac{4a - 3a}{27b^2} = \frac{a}{27b^2}. $$ {#eq:fug-critical}

*A check with numbers.* For carbon dioxide the constants 3.66 and 0.0428 give 304.7 K and 74.0 bar. The true values are 304.1 K and 73.8 bar. This is no wonder, for $a$ and $b$ were made from them. But the third value is a real test. $3b$ is 0.128 L/mol, and the measured critical volume is 0.094.
:::

The test has a neat form. Take the number $pV_\mathrm{m}/(RT)$ at the critical point. The constants cancel:
$$ \frac{p_\mathrm{c}V_\mathrm{c}}{RT_\mathrm{c}} = \frac{a}{27b^2} \times 3b \times \frac{27b}{8a} = \frac{3}{8} = \qty{0.375}{}. $$ {#eq:fug-three-eighths}
So the equation makes a promise about *each* gas, whatever its $a$ and $b$. @fig:fug-eighths has the answer of eight gases.

::: figure fig:fug-eighths {fig=p3-08-three-eighths width=1}
$pV_\mathrm{m}/(RT)$ at the critical point: measured for eight gases [@nistgas2026], and foretold by two equations. No gas reaches 0.375.
:::

All of them lie below it, between 0.23 and 0.30. And they lie close together. That is the interesting part. The equation is wrong by one third, but it is right that the number hardly depends on the gas. What makes ammonia and water fall behind? Their molecules hold each other with more than a plain pull, and you met this in P1.

## Where the flat piece belongs {#sec:fug-equal-areas}

The tube of Andrews has a flat piece, and the equation has a loop. What does a loop mean? @fig:fug-loop-means goes along it.

::: figure fig:fug-loop-means {fig=p3-08-what-the-loop-means width=1}
The parts of a cold line. The two outer pieces are real states. The next two are real for a while: a liquid that should boil and does not yet, and a gas that should have drops and has none yet. The middle piece cannot exist.
:::

On the middle piece a squeeze would *lower* the pressure. Think of a tube filled with such a substance. By chance one half gets a little denser. Its pressure falls, so the other half presses it together still more. In a moment you have one dense half and one thin half: two phases. So nature leaves out the middle. It goes straight across, from liquid to gas, at one pressure. But at which one? Between the lowest and the highest point of the loop, each pressure gives three volumes, and one of these pressures must be the right one.

Here the chemical potential helps. Liquid and gas stay side by side only if $\mu$ is the same in both. Otherwise matter goes over to the lower one.

::: derivation der:fug-equal-areas (Two equal areas)
At constant temperature $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$. Go along the curve from the liquid end $\mathrm{l}$ to the gas end $\mathrm{g}$ and add up:
$$ \mu_\mathrm{g} - \mu_\mathrm{l} = \int_\mathrm{l}^\mathrm{g} V_\mathrm{m}\,\mathrm{d}p. $$
Both ends have the same pressure $p_\mathrm{s}$, the pressure of boiling. We know $p$ as a function of $V_\mathrm{m}$ and not the other way round. So turn the integral with the product rule, $\mathrm{d}(pV_\mathrm{m}) = p\,\mathrm{d}V_\mathrm{m} + V_\mathrm{m}\,\mathrm{d}p$:
$$ \mu_\mathrm{g} - \mu_\mathrm{l} = p_\mathrm{s}(V_\mathrm{g} - V_\mathrm{l}) - \int_{V_\mathrm{l}}^{V_\mathrm{g}} p\,\mathrm{d}V_\mathrm{m}. $$
For balance this must be zero:
$$ p_\mathrm{s}(V_\mathrm{g} - V_\mathrm{l}) = \int_{V_\mathrm{l}}^{V_\mathrm{g}} p\,\mathrm{d}V_\mathrm{m}. $$ {#eq:fug-equal-areas}
On the left is a rectangle under the flat line. On the right is the area under the curve. They are equal when the piece that the loop cuts out *below* the line is as large as the piece that stands out *above* it.

*But wait.* We walked through the middle, where no real state is. May we? $\mu$ is a function of state, and its difference does not ask for the way. There is a way through real states only: warm the liquid, go around the top of the dome, and cool down again. The equation of state is one smooth function, and it gives the same difference on both ways. So we may take the one that is easier to compute.

*A check.* Near the critical point both pieces shrink to nothing, and the line sits on the bend, as it should.
:::

::: lean der:fug-equal-areas
**A computer checked this.** Lean checked both derivations of this section, for each positive $a$ and $b$ and for volumes larger than $b$. The two conditions have one solution and no other: $V_\mathrm{c} = 3b$ and $RT_\mathrm{c} = 8a/(27b)$. The pressure there is that of @eq:fug-critical, and $p_\mathrm{c}V_\mathrm{c}/(RT_\mathrm{c})$ is $\frac{3}{8}$. At every higher temperature the curve falls all the way, so it has no loop. And the balance of the two ends is the same as @eq:fug-equal-areas, for each smooth curve $p(V_\mathrm{m})$. For this, Lean took as given that $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ holds along the whole curve, also in the loop. How well the equation fits a real gas is a question for the laboratory.
:::

The rule is called Maxwell's construction. In @fig:fug-equal-areas you can find the pressure by eye.

::: figure fig:fug-equal-areas {fig=p3-08-equal-areas width=1 interactive=equal-areas}
A line of van der Waals at 0.9 of the critical temperature. The level at 0.647 cuts off two equal areas. If it lies higher, the lower area is larger, and $\mu$ of the gas is above that of the liquid.
:::

::: example ex:fug-equal-areas (The areas at 0.9 of the critical temperature)
Measure volume, pressure and temperature in units of the critical values, $v = V_\mathrm{m}/V_\mathrm{c}$ and so on. With @eq:fug-critical the equation of state becomes
$$ p/p_\mathrm{c} = \frac{8\,T/T_\mathrm{c}}{3v - 1} - \frac{3}{v^2}. $$ {#eq:fug-reduced}
Try $p/p_\mathrm{c} = 0.647$ at $T/T_\mathrm{c} = 0.9$. The cubic equation has the roots $v = 0.6034$, 1.0905 and 2.3488. The rectangle is $0.647 \times (2.3488 - 0.6034) = 1.129$. The area under the curve is
$$ \frac{8 \times \qty{0.9}{}}{3}\,\ln\frac{3 \times \qty{2.3488}{} - 1}{3 \times \qty{0.6034}{} - 1} + \frac{3}{\qty{2.3488}{}} - \frac{3}{\qty{0.6034}{}} = \qty{4.824}{} - \qty{3.695}{} = \qty{1.129}{}. $$
They are equal, so this is the pressure of boiling. In @lab:fug-equal-areas you find it with a ruler and by counting squares.
:::

::: example ex:fug-andrews-pressure (The equation against Andrews)
At 13.1 °C carbon dioxide is at $286.25/304.13 = 0.9412$ of its critical temperature. The equal areas are found by a small program: $p/p_\mathrm{c} = 0.781$. With $p_\mathrm{c} = 73.77$ bar this is 57.6 bar.

Andrews saw the first liquid at 48.9 atm on his gauge, and that is 49.5 bar. The tables of today have 48.6 bar [@nistgas2026]. So the equation has the right picture and the wrong number. It misses by 9 bar.
:::

## One curve for many gases {#sec:fug-one-curve}

Look at @eq:fug-reduced again. There is no $a$ and no $b$ in it. If van der Waals is right, all gases follow one and the same map, as soon as each of them is measured in its own critical units. That is a bold idea, and it does not need the exact form of the equation. @fig:fug-one-curve tests it with six gases.

::: figure fig:fug-one-curve {fig=p3-08-one-curve-for-many width=1}
$pV_\mathrm{m}/(RT)$ of six gases at 1.1, 1.2 and 1.5 of their critical temperatures. Each gas is measured in its own critical units [@nistgas2026]. The dashed curves are @eq:fug-reduced.
:::

Argon, methane and nitrogen fall on one curve almost perfectly. Carbon dioxide is close. Ammonia and water go a little way on their own. The dashed curves have the right form. For argon they miss by up to 0.11, and for water by up to 0.22. This is the *law of corresponding states*. Know two numbers of a gas, $T_\mathrm{c}$ and $p_\mathrm{c}$, and you know roughly all of its map.

Engineers wanted it better than roughly. They added a third number, the *acentric factor* $\omega$. It says how far the pressure of boiling at $0.7\,T_\mathrm{c}$ is below that of argon, in powers of ten:
$$ \omega = -1 - \log_{10}\frac{p_\mathrm{s}(\qty{0.7}{}\,T_\mathrm{c})}{p_\mathrm{c}}. $$
For argon and methane it is about 0, for carbon dioxide 0.224, and for ammonia 0.256. In 1976 Peng and Robinson put it into an equation that still has a loop [@peng1976]. We did not derive it, and nobody can derive it. It is a well chosen form [@xiao2025]:
$$ p = \frac{RT}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2 + 2bV_\mathrm{m} - b^2}. $$ {#eq:fug-peng-robinson}
Here $b = 0.0778\,RT_\mathrm{c}/p_\mathrm{c}$. The constant of the pull changes with the temperature:
$$ a = \qty{0.45724}{}\,\frac{R^2T_\mathrm{c}^2}{p_\mathrm{c}}\left[1 + \kappa\left(1 - \sqrt{T/T_\mathrm{c}}\right)\right]^2, \qquad \kappa = \qty{0.37464}{} + \qty{1.54226}{}\,\omega - \qty{0.26992}{}\,\omega^2. $$ {#eq:fug-pr-a}
A hot gas pulls less, and $\kappa$ says how much less. The equal areas work as before, and at 13.1 °C they give 48.7 bar. That is right to 0.1 bar. For the liquid it gives 0.0558 L/mol in place of 0.0526, so it is not perfect. Its number at the critical point is 0.307, and in @fig:fug-eighths you see how that compares.

::: check chk:fug-areas
1. In @fig:fug-check-areas a level lies too high or too low. Which is it? Which phase has the lower $\mu$ at this pressure, and what would happen in the tube?
2. Does @eq:fug-cubic have one real root or three at 48 °C?
3. A gas has $T_\mathrm{c} = 150$ K. How warm must it be to have the same place on the map as carbon dioxide at 335 K?
4. Why can nobody keep a substance on the middle piece of the loop, not even for a second?
:::

::: figure fig:fug-check-areas {fig=p3-08-check-areas width=0.9}
For @chk:fug-areas. A cold line and a level that somebody drew by eye.
:::

An equation with a loop draws the whole map with two or three numbers. But it is a guess about the form. Is there a way that needs no guess? There is, if you are modest and stay at low pressure.
