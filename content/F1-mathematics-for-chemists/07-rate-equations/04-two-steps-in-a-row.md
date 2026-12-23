---
title: Two steps in a row
---

Take out the sheet with your drawing. A turns into B, and B turns into C. You drew three curves and marked the highest place of B. In this section the three curves get their formulas. But you can judge your drawing before that, because the rules tell more than you may think.

## What B gets is what A loses {#sec:req-bookkeeping}

::: definition def:req-consecutive (Consecutive reactions) {lean="none: a definition, with nothing to prove"}
**Consecutive reactions** follow one another: the product of the first is the starting material of the second. The shortest case is A → B → C.
:::

Let both steps be of the first order, with $k_1$ for A → B and $k_2$ for B → C. Then write down for each substance what comes and what goes. @fig:req-chain-boxes does it with boxes and arrows. An arrow that leaves one box enters the next one, so each rate appears twice, once with a minus and once with a plus.

::: figure fig:req-chain-boxes {fig=f1-07-chain-boxes width=1}
Three boxes and two arrows. Below each box stands its rule for the slope. The rate $k_1[\mathrm{A}]$ is a loss for A and a gain for B, and $k_2[\mathrm{B}]$ is a loss for B and a gain for C.
:::

$$ \frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t} = -k_1\,[\mathrm{A}], \qquad \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1\,[\mathrm{A}] - k_2\,[\mathrm{B}], \qquad \frac{\mathrm{d}[\mathrm{C}]}{\mathrm{d}t} = k_2\,[\mathrm{B}]. $$ {#eq:req-chain-rules}

Add the three right sides. Everything cancels, and the sum is zero. No molecule is lost on the way, so $[\mathrm{A}] + [\mathrm{B}] + [\mathrm{C}] = [\mathrm{A}]_0$ at all times.

Now read, as in @sec:req-read. At the start there is only A. So A falls at once with the slope $-k_1[\mathrm{A}]_0$, and B rises at once with the same steepness. But C begins *flat*, because there is no B yet that could turn into it.

And where is B at its highest? There its curve is level, so its slope is zero:
$$ k_1\,[\mathrm{A}] = k_2\,[\mathrm{B}]. $$ {#eq:req-top}
At this moment B gets as much as it loses. So there must still be A! Suppose that A were empty. Then nothing would come in, B would have losses only, and it would have been falling for some time. Look at your sheet. If you put the top of B at the place where A runs out, you are in good company, and now you know why it cannot be there.

::: figure fig:req-chain-particles {fig=f1-07-chain-particles width=1}
Sixty-four molecules at five times, with $k_1 = 0.10$ and $k_2 = 0.15$ per minute. The numbers are the expected ones, rounded. B is at its highest after about 8 minutes. At that time 29 molecules are still A, and 16 are already C.
:::

## Undo the loss {#sec:req-undo}

The first rule we have solved already: $[\mathrm{A}] = [\mathrm{A}]_0\,\mathrm{e}^{-k_1t}$. The last one we do not need, because C is what is left when you take A and B away from the start. So the work is in the middle:
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1\,[\mathrm{A}]_0\,\mathrm{e}^{-k_1t} - k_2\,[\mathrm{B}]. $$ {#eq:req-middle}

Can we separate it? No. The right side is a sum, and no division brings $[\mathrm{B}]$ to the left and $t$ to the right. Can we measure the distance from a resting value? Not here either. The supply $k_1[\mathrm{A}]$ changes all the time, so there is no fixed value to measure from. We need one more idea.

Here is the trouble: B changes for two reasons. If the loss were not there, only arrivals would count, and we would add them up as in Chapter 5. So let us take the loss away. We cannot stop it in the flask, but we can undo it on paper. B on its own would shrink by the factor $\mathrm{e}^{-k_2t}$. So do not follow $[\mathrm{B}]$. Follow
$$ u = [\mathrm{B}]\;\mathrm{e}^{k_2t}. $$
The factor grows as fast as B decays. If nothing arrives, $u$ stands still. So $u$ can change for one reason only, and that is an arrival. The factor has a name, the [integrating factor]{.idx}, because it turns the equation into an integral.

::: derivation der:req-chain (The curve of the middle substance)
1. *The slope of $u$.* It is a product, so by @sec:the-rules
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t}\,\mathrm{e}^{k_2t} + k_2\,[\mathrm{B}]\,\mathrm{e}^{k_2t}. $$
2. *Put in the rule* @eq:req-middle for the slope of B. The two terms with $k_2[\mathrm{B}]$ cancel. That was the plan. Left is
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = k_1\,[\mathrm{A}]_0\,\mathrm{e}^{-k_1t}\,\mathrm{e}^{k_2t} = k_1\,[\mathrm{A}]_0\,\mathrm{e}^{(k_2 - k_1)t}. $$ {#eq:req-u}
3. *Add up.* On the right stands the time only, as in Chapter 5. At the start $u = 0$, because there is no B. So, if $k_1$ and $k_2$ are different,
$$ u = \frac{k_1}{k_2 - k_1}\,[\mathrm{A}]_0\left(\mathrm{e}^{(k_2 - k_1)t} - 1\right). $$
4. *Go back to B.* Multiply by $\mathrm{e}^{-k_2t}$:
$$ [\mathrm{B}] = [\mathrm{A}]_0\,\frac{k_1}{k_2 - k_1}\left(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}\right). $$ {#eq:req-chain}
:::

::: figure fig:req-integrating-factor {fig=f1-07-integrating-factor width=1}
What the factor does. In the first line two things change B. After multiplying, the left side is the slope of one product, and the loss has gone into it.
:::

Now do what you always do and test it. At $t = 0$ both exponentials are 1, so $[\mathrm{B}] = 0$. After a long time both are zero, and B is gone. For the slope at the start, the bracket has the slope $-k_1 + k_2$. The fraction in front cancels it, and $k_1[\mathrm{A}]_0$ is left, as the rule says.

What about $k_2 < k_1$? Then the fraction is negative. But the bracket is negative too, since now $\mathrm{e}^{-k_1t}$ is the smaller one. So B is positive in both cases. For $k_1 = k_2$ the formula gives zero divided by zero, and Section 7.5 looks at that.

The formula has a simple picture: B is the *difference* of two falling curves, drawn in @fig:req-b-as-difference. They start at the same height, so B starts at zero. The faster one drops away first, and the gap opens. Then the slower one comes down too, and the gap closes.

::: figure fig:req-b-as-difference {fig=f1-07-b-as-difference width=1}
Left: the two exponentials for 0.10 and 0.15 per minute. The height of the grey field is their difference. Right: the difference times 128. That is B, because $k_1/(k_2 - k_1)$ is 2 here, and the start is 64.
:::

::: example ex:req-chain (Sixty-four molecules)
Let $k_1 = 0.10$ and $k_2 = 0.15$ per minute, with 64 molecules of A at the start. *How many are A, B and C after 5 minutes?*

$$ [\mathrm{A}] = 64\,\mathrm{e}^{-\qty{0.50}{}} = \qty{38.8}{}, \qquad [\mathrm{B}] = 64 \times \frac{\qty{0.10}{}}{\qty{0.05}{}}\left(\mathrm{e}^{-\qty{0.50}{}} - \mathrm{e}^{-\qty{0.75}{}}\right) = 128 \times \qty{0.1342}{} = \qty{17.2}{}. $$
The rest is C: $64 - 38.8 - 17.2 = 8.0$. The same for other times:

| Time, min | 0 | 5 | 8 | 15 | 30 |
| --- | --- | --- | --- | --- | --- |
| A | 64 | 38.8 | 28.8 | 14.3 | 3.2 |
| B | 0 | 17.2 | 19.0 | 15.1 | 5.0 |
| C | 0 | 8.0 | 16.3 | 34.7 | 55.9 |

Compare C after 5 minutes and in the 3 minutes that follow. At first C is slow, because its supply has yet to form.
:::

## The top of the curve {#sec:req-top}

::: derivation der:req-tmax (When is there most of B?)
At the top the slope of @eq:req-chain is zero. The factor in front does not matter for this. The slope of the bracket is
$$ -k_1\,\mathrm{e}^{-k_1t} + k_2\,\mathrm{e}^{-k_2t} = 0, \qquad\text{so}\qquad \frac{k_2}{k_1} = \mathrm{e}^{(k_2 - k_1)t}. $$
Take the logarithm and divide:
$$ t_\mathrm{max} = \frac{\ln(k_2/k_1)}{k_2 - k_1}. $$ {#eq:req-tmax}
:::

::: lean der:req-tmax
**A computer checked this.** Lean checked that there is most of B at the time in @eq:req-tmax and less at each other time, for any two different positive constants. This is more than a slope of zero, because a curve is flat at a lowest point too. Three things went in as they are: there is some A and no B at the start, both steps are of first order, and neither of them runs back.
:::

For the 64 molecules this gives $\ln 1.5/0.05 = 8.1$ minutes. At this time 28.4 molecules are A, 19.0 are B, and 16.6 are C. Test it with @eq:req-top: B gets $0.10 \times 28.4 = 2.8$ molecules per minute, and it loses $0.15 \times 19.0 = 2.8$.

::: figure fig:req-flat-top {fig=f1-07-flat-top width=1}
The gain $k_1[\mathrm{A}]$ and the loss $k_2[\mathrm{B}]$ of the 64 molecules, above, and B, below. As long as the gain is larger, B rises. Where the two curves cross, B is at its top.
:::

So this is what your drawing should show. A falls like every first-order curve. C begins flat and then climbs the more steeply the more B there is. It is steepest exactly where B has its top. And B has its top while A is still well above zero: here 44 percent of A are left. Try other constants in @fig:req-chain. You can move the top far to the right, and you can make it low and flat. With a second step that is much slower A is nearly gone when the top comes. But some of it is always left.

::: figure fig:req-chain {fig=f1-07-chain width=1 interactive=chain-of-two}
A, B and C with the two constants 0.10 and 0.15 per minute. The dashed line stands at the top of B, after 8.1 minutes. In the moving version you set both constants.
:::

## Six hours after the wash {#sec:req-generator}

Now to the column. A is the molybdenum with $k_1 = 0.010510$ per hour, and B is the technetium with $k_2 = 0.115396$ per hour. The wash takes the technetium out, so at eight o'clock B is zero and the clock starts. (No wash is perfect. We count with one that is.)

One detail of the nucleus is new. Of 100 molybdenum nuclei only 87.6 turn into technetium-99m. The others take a short cut to the next nucleus [@lnhb]. So the technetium has to be multiplied by 0.876, at all times. For the question of the opening this makes no difference, because we compare technetium with technetium.

::: example ex:req-generator (How full is the column at two in the afternoon?)
*When is it fullest?* By @eq:req-tmax
$$ t_\mathrm{max} = \frac{\ln(\qty{0.115396}{}/\qty{0.010510}{})}{(\qty{0.115396}{} - \qty{0.010510}{})/\mathrm{h}} = \frac{\qty{2.3960}{}}{\qty{0.104886}{}/\mathrm{h}} = \qty{22.8}{h}. $$
That is a little before seven o'clock the next morning.

*What share of this is there after 6 hours?* The fraction in front of @eq:req-chain is the same at both times, so we compare the brackets:
$$ \mathrm{e}^{-\qty{0.0631}{}} - \mathrm{e}^{-\qty{0.6924}{}} = \qty{0.9389}{} - \qty{0.5004}{} = \qty{0.4385}{} \quad\text{at 6 h}, \qquad \qty{0.7866}{} - \qty{0.0716}{} = \qty{0.7149}{} \quad\text{at 22.8 h}. $$
The quotient is 0.613. *At two in the afternoon the column holds 61 percent of its highest amount.* Answer 3 of the vote was right.

| Hours after the wash | 3 | 6 | 12 | 24 | 48 | 72 |
| --- | --- | --- | --- | --- | --- | --- |
| Share of the highest amount, % | 37 | 61 | 88 | 99.9 | 84 | 66 |
:::

::: figure fig:req-generator-curve {fig=f1-07-generator-curve width=1 interactive=second-wash}
The technetium in the column after a wash at eight o'clock, in percent of its highest amount. In the moving version you choose the hour of a second wash and see what is there on the next morning.
:::

Look again at the wrong answers of the vote. "A quarter" took the filling for a straight line. But the column fills fast at first, while there is little technetium that can decay, and slowly at the end. "Half" is close to a good idea. If the molybdenum gave a steady supply, then by @eq:req-approach the way to the resting value would be half done after one half-life of technetium. But the supply gets weaker with time, the top is lower than that resting value, and so 6 hours bring you more than half of the way to the top. And "nearly nothing" compared with the wrong number. Six percent of the molybdenum is little for the molybdenum. For the technetium it is most of what there will ever be.

So one wash a day suits this pair, and the guide of the opening says the same [@eanm2019, page 68]. After 24 hours the column is one hour past its top, and near a top a curve is flat. If the pharmacist is two hours late, nobody will notice.

::: remark rem:req-label (Why the label of the maker says 47 percent)
The label of a real generator says that about 47 percent of the maximum is reached after 6 hours, and 95 percent after 23 hours [@dailymed2026b]. We have 61 percent. Who is wrong? Perhaps nobody. A share needs a whole, and the two may use different ones.

We compared the technetium with its highest amount after this wash. You can also compare it with the molybdenum that is there at the same moment. This quotient has no top. It climbs and comes to rest, as you will see below. At 6 hours it has done the part $1 - \mathrm{e}^{-(k_2 - k_1)t} = 47$ percent of its way. That is the number of the label. But at 23 hours it gives 91 percent and not 95, and the label does not say how its numbers were found. So this is a guess, and it explains one number out of two. The habit to keep is the question: *percent of what?*
:::

## The daughter follows the mother {#sec:req-follows}

What happens if nobody washes the column for days? The term $\mathrm{e}^{-k_2t}$ dies away quickly, and after two days it is 0.4 percent. What remains is $\mathrm{e}^{-k_1t}$, the exponential of the *molybdenum*. So the technetium, with its half-life of 6 hours, now falls with a half-life of 66 hours. It has not become more stable. Each nucleus still goes with the same chance per hour. But new ones come, and the supply sets the pace (@fig:req-daughter-follows).

People in a hospital do not count nuclei. They measure the *activity*, the number of nuclei that change per second. It is $k$ times the number of nuclei, so $k_1N_1$ for the molybdenum and $k_2N_2$ for the technetium. With the factor 0.876, the quotient of the two is
$$ \frac{k_2N_2}{k_1N_1} = \qty{0.876}{}\,\frac{k_2}{k_2 - k_1}\left(1 - \mathrm{e}^{-(k_2 - k_1)t}\right). $$ {#eq:req-activity}
After a long time the bracket is 1, and the quotient rests at $0.876 \times 0.115396/0.104886 = 0.964$. Both activities go down, and they go down together, like a mother who walks away with a child at her hand.

::: figure fig:req-daughter-follows {fig=f1-07-daughter-follows width=1}
The two activities on a column that nobody washes after the start. The axis has powers of ten, so an exponential is a straight line. After two days the two lines run side by side. The dashed line is technetium that is taken off the column after three days. It gets no supply, and it falls with its own half-life.
:::

At the top the technetium gets as much as it loses, as in @eq:req-top. With the factor the gain is $0.876\,k_1N_1$ and the loss is $k_2N_2$, so the quotient is there exactly 0.876. By that time 78.7 percent of the molybdenum is left. So the best wash gives $0.876 \times 0.787 = 0.69$ of the activity that the molybdenum had at the start.

::: example ex:req-milking (A week of mornings)
A column is washed empty at eight o'clock on Monday, and then each morning at eight. *What does it give on the following days?*

In 24 hours the molybdenum falls to $\mathrm{e}^{-0.25225} = 0.777$. Each day starts with an empty column and with 0.777 times the molybdenum of the day before. Everything else is the same. So each wash gives 0.777 times the wash before it. The first one gives 0.689, and the table counts both activities in percent of the molybdenum on Monday:

| Morning | Tue | Wed | Thu | Fri | Sat | Sun | Mon |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mo-99 | 78 | 60 | 47 | 36 | 28 | 22 | 17 |
| Tc-99m | 69 | 53 | 42 | 32 | 25 | 20 | 15 |

On the next Monday the column gives 22 percent of what it gave on Tuesday. Nothing is broken. The molybdenum has gone, and a new column has to come.
:::

::: figure fig:req-generator-week {fig=f1-07-generator-week width=1}
The activity in the column over a week with one wash each morning, in percent of the molybdenum on Monday. The technetium starts again from zero each time, and each arch is 0.777 times as high as the last one.
:::

::: check chk:two-steps-in-a-row
1. Write down the rules for the slopes of A → B → C → D, with three constants. Check them with the sum.
2. Let $k_1 = 0.30$ and $k_2 = 0.10$ per hour. When is there most of B? What changes when the two constants change places?
3. At the top of B somebody measures $[\mathrm{A}] = \qty{0.20}{mol/L}$, with the first pair of constants of question 2. How much B is there?
4. A student draws C as a curve that is steepest at the start. What does he believe about B?
5. Why does $u = [\mathrm{B}]\,\mathrm{e}^{k_2t}$ never fall?
:::

In both examples the constants were what they were. What happens when one step is much faster than the other? Then the formula gets short, and sometimes you do not see the middle substance at all.
