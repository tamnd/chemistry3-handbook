---
title: Four wrong readings
---

A rate equation can be solved without a mistake and still be read wrongly. Kinsey Bain and her colleagues asked 44 students to think aloud while they explained such equations and worked with them. The authors wanted to see how people bring the mathematics and the chemistry together, and the students did this in many different ways [@bain2018]. Gültekin Cakmakci gave tasks on reaction rates to 191 students. Several wrong ideas of the school pupils were still there in those who would soon be teachers [@cakmakci2010].

So nobody is safe, and we have fallen into each of these four ourselves. Answer the question in each box before you read on.

::: misconception mis:req-empty (B is largest when A is empty)
A turns into B, and B into C. Somebody wants as much B as possible, so she waits until all of A is used up. Is this the best time to stop?

No. She comes too late. At the top B gets as much as it loses, and it can only get something while A is still there (@sec:req-top). With $k_1 = 0.10$ and $k_2 = 0.15$ per minute the top comes after 8.1 minutes, and 44 percent of A are left. After 40 minutes less than 2 percent of A are left, and then B has fallen to 3 percent (@fig:req-empty-at-the-top). The picture behind the mistake is a bucket that is poured into another one. It would be right if B waited until all of A had come. But a molecule of B does not wait for the others.
:::

::: figure fig:req-empty-at-the-top {fig=f1-07-empty-at-the-top width=1}
Left: a drawing that many people make, with the top of B at the place where A is empty. Right: the curves for 0.10 and 0.15 per minute. At the top of B a good part of A is still there.
:::

::: misconception mis:req-slow-first (The slow step comes first, or it does not count)
In one flask the slow step is the first of two, and in another it is the second. The constants are the same. In which flask does the product come later?

In neither. The product waits for both steps, and the slow one has the larger share of the waiting time, wherever it stands (@sec:req-bottleneck). What the order changes is the amount of B on the way. With the slow step last, B piles up. The idea has a true core, and it comes from a special case. In many mechanisms the slow step is the first one, and then B is rare and you hardly see it.
:::

::: misconception mis:req-compute-now (The equals sign means "compute now")
The line says $\mathrm{d}[\mathrm{B}]/\mathrm{d}t = k_1[\mathrm{A}] - k_2[\mathrm{B}]$. A friend puts in the amounts at the start, 64 and 0, with $k_1 = 0.10$ per minute, and gets 6.4. "Good," he says, "the solution is 6.4." Is it?

No. He has found the slope at one moment. One minute later there is less of A and some of B, and the same line gives another number, 4.9 with $k_2 = 0.15$ per minute (@fig:req-compute-now). The solution of the equation is a whole curve, and at each of its points the slope must agree with the right side (@sec:req-answer-is-a-curve). Read the sign as "is equal to, at every time". What he did is still useful. It is the first step of the walk in @sec:req-walk.
:::

::: figure fig:req-compute-now {fig=f1-07-compute-now width=1}
One equation and many slopes. The line gives 6.4 per minute at the start, 2.8 after three minutes, 0 at the top and −0.8 after 20 minutes. The solution is the curve that has the right slope at each of its points.
:::

::: misconception mis:req-good-fit (A good fit shows that the mechanism is right)
A curve for A → B → C misses the measured points by 1 percent. The points themselves are good to 1 percent. Is the mechanism proved?

No. In @sec:req-swap two mechanisms, slow then fast and fast then slow, gave the same curve in all its digits. If one of them fits, the other one does too, and in nature only one of them happens. A bad fit can show that a mechanism is wrong. A good fit leaves it in the race, together with all others that give the same curve. To choose among them you need an experiment for which they foretell something different, like the hot wire of @sec:req-decide.
:::

::: check chk:four-wrong-readings
Which of these sentences are wrong? Repair them. (a) "At its top B is as large as A." (b) "When the second step is slow, B piles up." (c) "I have measured C every minute, with great care. So I know which step is the slow one." (d) "The concentration of B is zero at the start, so its slope is zero too."
:::
