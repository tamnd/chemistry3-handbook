---
title: Ammonia with real gases
---

At 100 atmospheres nobody should call a gas ideal. Chapter 8 gave us the tool for this case, the fugacity coefficient $\phi$ of each gas in the mixture. So our 16.2 percent is an answer for a gas that does not exist. We repair it now. What do you expect: will the better theory come nearer to 16.35?

## Three gases, three factors {#sec:sqz-phi-three}

The activity of a gas in the mixture is $\phi_\mathrm{B}\,x_\mathrm{B}\,p/p^\circ$. If $\phi$ is above 1, the gas pushes harder than an ideal one. If it is below 1, its neighbours hold it back. We take the equation of Peng and Robinson with the mixing rules of Chapter 8 (@eq:fug-mix-ab, @eq:fug-phi-pr-mix). At 450 °C all three gases are far above their critical temperatures, and the factors stay close to 1 for a long way (@fig:sqz-phi-of-three).

::: figure fig:sqz-phi-of-three {fig=p3-13-phi-of-three width=1}
The fugacity coefficients of the three gases at 450 °C, in the mixture that is in balance at each pressure. At 100 atmospheres they are 1.036, 1.023 and 0.994.
:::

Nitrogen and hydrogen push a little harder than ideal gases. In a gas so hot, the molecules feel mainly that they take up room. Ammonia is the stickiest of the three, and it is a little below 1. Both effects favour ammonia. Its partners are more eager to leave the mixture, and ammonia is content to stay.

## One factor for all {#sec:sqz-factor}

In @eq:sqz-k-phi the three numbers go into one, $K_\phi = \phi(\ce{NH3})^2/(\phi(\ce{N2})\,\phi(\ce{H2})^3)$. Look at the powers. Hydrogen is only 2.3 percent above 1, but it counts three times. At 100 atmospheres $K_\phi$ is 0.891. The mixture settles as if its constant were $4.90/0.891 = 5.50$, in units of $10^{-5}$. @fig:sqz-k-phi has the factor up to 1000 atmospheres.

::: figure fig:sqz-k-phi {fig=p3-13-k-phi width=1}
The factor $K_\phi$ at 450 °C against the pressure. It begins at 1 and falls. At 300 atmospheres it is 0.66, and at 1000 it is 0.22.
:::

$K$ itself has not changed. Pressure still does not touch it. What moves is the sum that we make from the mole fractions. If you ignore $\phi$ and compute $Q_x(p^\circ/p)^2$ from a measured mixture, you will find a "constant" that grows with the pressure. In old papers you can see such columns. The constant did not grow. The gas stopped being ideal.

With an inert gas the same tool gives the small shift that we left open in @sec:sqz-argon: put argon into the mixture, compute all $\phi$ again, and look for the new balance.

## Round and round {#sec:sqz-round}

There is a knot in this. To compute $\phi$ we must know the mixture. To find the mixture we need $\phi$. Chapter 8 met the same knot, and it opens in the same way: guess, compute, and use the answer as the next guess (@fig:sqz-iterate).

::: example ex:sqz-real (Ammonia at 100 atmospheres, real gases)
The system is the mixture of @ex:sqz-ideal, now with real gases. We need its share of ammonia at 450 °C and 101.325 bar.

*First round.* Start with the ideal answer, 16.18 percent. For this mixture the equation of Peng and Robinson gives $\phi$ of 1.0359 for nitrogen, 1.0231 for hydrogen and 0.9947 for ammonia. So
$$ K_\phi = \frac{\qty{0.9947}{}^2}{\qty{1.0359}{} \times \qty{1.0231}{}^3} = \qty{0.892}{}, \qquad q = \frac{\qty{0.2303}{}}{\sqrt{\qty{0.892}{}}} = \qty{0.2439}{}. $$
@eq:sqz-root turns this into $y = 0.1686$.

*Second round.* With 16.86 percent of ammonia the factors hardly move, $K_\phi = 0.891$ and $y = 0.1687$. A third round changes nothing. The answer is 16.9 percent.

*Second way.* For a small change you can see it coming without a computer. At low $y$ the share goes with $q$, and $q$ goes with $1/\sqrt{K_\phi}$. Here $1/\sqrt{0.891}$ is 1.06. That would lift 16.2 to 17.1. The curve in @fig:sqz-one-equation-one-root bends, so we get less, about seven tenths of the rise. Seven tenths of 0.95 are 0.7, and $16.2 + 0.7 = 16.9$.
:::

::: figure fig:sqz-iterate {fig=p3-13-iterate width=1}
The knot and how it opens. Two rounds are enough at 100 atmospheres. At 300 atmospheres it takes three: 32.0, 35.3, 35.4.
:::

## The better theory misses by more {#sec:sqz-worse}

Now compare. The gas of an ideal world has 16.2 percent, the gas of Peng and Robinson 16.9, and the gas in the tube had 16.35 (@fig:sqz-better-theory-worse-hit). The simple theory missed by 0.2. The better one misses by 0.5.

::: figure fig:sqz-better-theory-worse-hit {fig=p3-13-better-theory-worse-hit width=1}
Three answers to one question, 450 °C and 100 atmospheres. The axis does not begin at zero, so look at the numbers and not at the lengths.
:::

What would you do? You could throw the better theory away. You could look for a model of the gas that brings the number down. Both are bad ideas, and we can say why. We have good reasons to trust $\phi$ here. Chapter 8 tested the equation on gases that somebody measured (@sec:fug-test, @sec:fug-hot-gases). And the signs are what you expect from hot molecules that take up room.

There is another way to read the three numbers. *Perhaps the ideal answer was right for the wrong reason.* Suppose that something else in our sum is a little off and gives too much ammonia. The ideal gas law gives too little. Then the two mistakes hide each other, and when you repair one of them, the other one comes out (@fig:sqz-two-errors-cancel).

::: figure fig:sqz-two-errors-cancel {fig=p3-13-two-errors-cancel width=1}
Two shifts at 450 °C, in percentage points. At 100 atmospheres they have the same size and opposite signs. At 10 atmospheres one of them is nearly gone. The next section has the reason for the shift of the heat.
:::

How can we find out? By going where one of the two errors cannot be. At 10 atmospheres every gas is nearly ideal, $K_\phi$ is 0.99, and real and ideal answers are the same to one part in two hundred. If the fault were in the gas, the miss would be gone at 10 atmospheres. Larson and Dodge measured there too. That is the next section.

First a warning about the high end. @fig:sqz-ideal-real-measured goes to 1000 atmospheres. The ideal gas and the gas of Peng and Robinson part company, 52 against 64 percent. Which is nearer to the truth? The table of Larson and Dodge stops at 100, and an equation with two constants for each gas is no witness at 1000. The dashed part of the lines is a computation and not knowledge.

::: figure fig:sqz-ideal-real-measured {fig=p3-13-ideal-real-measured width=1}
Ammonia at 450 °C up to 1000 atmospheres, for ideal and for real gases. The points of 1923 end at 100. Beyond them we have no measured point.
:::

::: check chk:ammonia-real
1. For another reaction, $\ce{A + B <=> C}$, @fig:sqz-check-phi-direction gives the three $\phi$ at some pressure. Does the real mixture have more or less C than an ideal one?
2. At 1000 atmospheres $K_\phi$ is 0.219. By which factor does $q$ grow, compared with an ideal gas?
3. Somebody has measured $y = 0.1635$ at 100 atmospheres and computes $K$ with @eq:sqz-one-equation for ideal gases. Is the result too large or too small?
4. "The ideal gas law is nearer to the experiment here, so for ammonia it is the better law." What do you answer?
:::

::: figure fig:sqz-check-phi-direction {fig=p3-13-check-phi-direction width=0.85}
For question 1. The fugacity coefficients of three invented gases.
:::
