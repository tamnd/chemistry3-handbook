---
title: Once, and every year
---

A family buys a car for 20,000 euros. In the first month it also pays 80 euros for petrol. "This month the car has cost us 20,080 euros", says the father. "And next month it costs 80." Something is wrong with this account. But what?

He has added a sum that is paid *once* to a sum that is paid *every month*. The car will drive for ten years. The petrol of March is gone at the end of March.

## Two purses {#sec:cos-two-purses}

Every plant has the same two purses.

::: definition def:cos-capital (Capital cost) {lean="none: a definition of a word, with nothing to prove"}
The **capital cost** of a plant is the sum that is paid once, to build it. Its unit is money: dollars, euros.
:::

::: definition def:cos-operating (Operating cost) {lean="none: a definition of a word, with nothing to prove"}
The **operating cost** of a plant is what it costs to run it. Its unit is money for a time, or money for a tonne: dollars for a year, dollars for a tonne.
:::

The units tell you that you cannot add them. A sum in dollars and a sum in dollars for a year are as different as a lake and a river. In Chapter 2 you learned not to add kilograms and kilograms for an hour. This is the same rule.

The operating cost has two kinds inside. *Gas* is paid for each tonne. When the plant stands still, no gas is bought. *People, repairs and insurance* are paid for each year. The plant may stand still, and the bill still comes.

::: figure fig:cos-once-and-every-year {fig=t1-12-once-and-every-year width=1}
A plant for 100 million dollars, two ways to look at it. On the left the money is paid once. On the right the same sum is lent at 10 percent and paid back in ten equal steps, 16.3 million in each year.
:::

## Turn one into the other {#sec:cos-one-axis}

You want both on one axis. So turn the sum that is paid once into a sum for each year. The easiest way to think of it is a loan. A bank pays for the plant today, and the firm pays the bank back, with the same amount in each year.

How much? "100 million over ten years, that is 10 million a year." This is too little, because the bank also asks for *interest*. At a rate of 10 percent somebody who borrows 100 owes 110 after one year. Look at a small loan: 100 dollars, three years, 10 percent. The right payment is 40.21 dollars in each year. Test it:

| Year | Owed at the start | With interest | Paid | Left |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 100.00 | 110.00 | 40.21 | 69.79 |
| 2 | 69.79 | 76.77 | 40.21 | 36.56 |
| 3 | 36.56 | 40.21 | 40.21 | 0.00 |

After the third payment nothing is left. And how do you find the 40.21?

::: theorem thm:cos-yearly-share (The yearly share)
A sum $C$ is lent at the yearly rate $i$ and paid back in $N$ equal payments, one at the end of each year. Each payment is
$$ C \cdot \frac{i}{1 - (1+i)^{-N}} . $$ {#eq:cos-yearly-share}
For $i = 0$ it is $C/N$.
:::

::: lean thm:cos-yearly-share
**A computer checked this.** Lean followed the debt from year to year. After $N$ equal payments it is zero when, and only when, the payment is the one of @eq:cos-yearly-share. For $i = 0$ it is $C/N$. That the yearly rate and the payment stay the same for all years went in as it is.
:::

*Where it comes from.* A payment that comes after one year is worth less today, because money of today could grow by the factor $1+i$ until then. So a payment $P$ after one year counts as $P/(1+i)$ today, after two years as $P/(1+i)^2$, and so on. All $N$ of them together must be worth $C$ today. This is a sum in which each term is the last one times $1/(1+i)$, and @exr:cos-derive-share adds it up.

*Test it.* For three years at 10 percent: $1.1^{-3} = 0.7513$, and $0.10/(1 - 0.7513) = 0.4021$. That is the 40.21.

::: example ex:cos-yearly-share (Ten years or twenty)
*The question.* Which part of its price does a plant cost in each year, if it is paid over 20 years at 5 percent? At 10 percent? And over 10 years at 10 percent?

*20 years, 5 percent:* $1.05^{-20} = 0.3769$, so $0.05/0.6231 = 0.0802$. That is 8.0 percent in each year.

*20 years, 10 percent:* $1.10^{-20} = 0.1486$, so $0.10/0.8514 = 0.1175$. That is 11.7 percent.

*10 years, 10 percent:* $1.10^{-10} = 0.3855$, so $0.10/0.6145 = 0.1627$. That is 16.3 percent.

*Look back.* Over 20 years at 10 percent the firm pays $20 \times 11.7 = 235$ percent of the price. More than half of it is interest. Who lends the money, and at which rate, moves the cost of a tonne as much as a good engineer does.
:::

::: figure fig:cos-loan-slider {fig=t1-12-loan-slider width=1 interactive=cos-loan}
The yearly share for each number of years. Change the rate and the years. For many years the curve does not go to zero. It goes to the rate itself: a loan that never ends costs its interest.
:::

Now the 168 dollars of @sec:cos-bar-of-a-tonne lose their secret. Our plant costs 500 million dollars, paid over 20 years at 10 percent. That is 58.7 million in a year. Divide by the 350,000 t of a year, and you have 168 dollars for each tonne.

You may object: "But our firm has no loan. It paid with its own money." Then the firm gave up what this money could have earned elsewhere. The sum is the same, only nobody sends a letter about it.

## The clock costs money {#sec:cos-hours}

The gas is paid for each tonne. The plant and the people are paid for each year, together 76.2 million dollars, whether anybody works or not. So the fewer hours a plant runs, the fewer tonnes have to carry this sum (@fig:cos-hours-of-a-year).

::: figure fig:cos-hours-of-a-year {fig=t1-12-hours-of-a-year width=1}
What a tonne costs, against the hours that the plant runs in a year. Our round numbers. A year has 8760 hours.
:::

At 8400 hours a tonne costs 368 dollars. At 4200 hours it is 586: the gas is still 150, and the other part has doubled from 218 to 436. This is why a large plant runs day and night, on Sunday and on New Year's Eve. It is not that ammonia is needed at three in the morning.

And when is it better to stop? Here many people make a mistake. Suppose the price of ammonia falls to 300 dollars. Our tonne costs 368. Close the plant? Wait. If you close it, you save the 150 for the gas, and you still owe the 76.2 million. If you run it, each tonne brings 300, pays its gas and leaves 150 to carry the rest. You lose money, but you lose less than with a closed plant. Only when the price falls below the cost of the *gas* is it better to stop at once.

In August 2022 this happened. Gas was so dear in Europe that the industry stopped 70 percent of its ammonia plants for a time, "as production had become unprofitable" [@eufertilisers2022]. The plants were not broken. Their balances still closed. The sum for a tonne did not.

::: figure fig:cos-check-once-or-every-year {fig=t1-12-check-once-or-every-year width=1}
For question 1 below. Ten costs of a small brewery, in no order.
:::

::: check chk:cos-once
1. Sort the ten costs of @fig:cos-check-once-or-every-year into three groups: paid once, paid for each year, paid for each litre. For which of them do you have a doubt?
2. A machine costs 50,000 euros and lasts ten years. The rate is 5 percent. What does it cost in each year? How much would it be without interest?
3. A plant runs only half of the hours. Does its tonne cost twice as much? When would it?
4. The price of ammonia is 200 dollars for a tonne, and our plant pays 150 for the gas. Run or stop?
:::
