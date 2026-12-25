---
title: Cut at each nine
---

Before we compute anything, we make chains. No flask is needed. A row of random digits does it.

## A chain from digits {#sec:flr-chain-from-digits}

Walk along a chain, from one end to the other. At each unit you ask: is there a link to the next unit? In a batch with $p = 0.9$ the answer is *yes* nine times in ten. When it is *no*, the chain ends here.

A random digit can answer this question. There are ten digits, and each one comes with the same chance. Let 0 to 8 mean *yes, go on*, and let 9 mean *no, this was the last unit*. Then each digit is one unit, and a chain ends after each nine.

::: figure fig:flr-digits-cut-at-nine {fig=m1-05-digits-cut-at-nine width=1}
Sixty random digits. A line stands after each 9. The numbers above are the lengths of the seven chains that are complete.
:::

The first chain of @fig:flr-digits-cut-at-nine has 8 units, the second one 17 and the third one 7. Then come two short ones and one of a single unit. Go on like this for some rows, and you have a crowd of chains (@fig:flr-sample-of-forty-chains).

::: figure fig:flr-sample-of-forty-chains {fig=m1-05-sample-of-forty-chains width=1 interactive=chance-draws-lengths}
The first forty chains of the same digits, in the order in which they come. Each bar is one chain. The dashed line is the mean that the rule promises, 10 units. Simulated. The moving picture on the web draws chains of its own.
:::

Look at the picture for a moment. No bar has told the next one how long to be. There are bars of one unit beside a bar of 39. The mean of these forty chains is 9.25 units, and the rule for a long row of digits is 10.

Why does the picture hold for a flask? Because we made the same assumption twice. In the flask an end reacts with the chance $p$, and it does not know how long its chain is (@sec:stg-tail). In the row of digits a unit gets its link with the chance 0.9, and no digit knows the ones before it.

## From one thread to a curve {#sec:flr-three-views}

A chemist has three pictures of the same thing (@fig:flr-three-views-of-chance). On the bench there is a thread or a lump. In the mind there is a crowd of chains of many lengths. On paper there is a curve: length to the right, number of chains upwards.

::: figure fig:flr-three-views-of-chance {fig=m1-05-three-views-of-chance width=1}
One sample in three views: a thread, its chains, and the curve that counts them. Number of chains against length, computed for $p = 0.9$.
:::

The rest of this chapter is about the third picture. But go back to the second one whenever a formula looks strange.

## Many digits are calm {#sec:flr-many-are-calm}

One chain can have any length. Nobody can foretell it. Take ten chains and look at their mean. In our digits the first ten have a mean of 6.8, and another ten have 19.0. That is still wild.

Now take all 96 chains of a page with 1000 digits. Their mean is 10.29. With 100,000 digits it would be nearer still. The single draw stays wild, and the crowd gets calm (@fig:flr-calm-crowd).

::: figure fig:flr-calm-crowd {fig=m1-05-calm-crowd width=1}
The mean length after each new chain, for three rows of digits. At the left the lines jump, and to the right they come together at 10. Simulated.
:::

How calm is a real flask? A crowd of $n$ random events scatters by about $\sqrt n$. The gram of nylon in the opening has $3.7\times10^{17}$ chains with 37 units. The root of this number is $6\times10^8$. So the count can be off by $6\times10^8$ chains. That sounds like many, but it is less than two parts in a billion.

And the town? Here 1250 people have the age of 37, and the root is 35. This would be 3 percent. In truth the error is larger, because the ages of a town are not a matter of independent draws. The flask wins twice: it has more members, and they do not know of each other.

::: figure fig:flr-check-count-from-digits {fig=m1-05-check-count-from-digits width=0.95}
Forty digits from another page.
:::

::: check chk:flr-cut-at-each-nine
1. Cut the digits of @fig:flr-check-count-from-digits after each 9. Which lengths do you get? What is the mean of the complete chains?
2. You want chains for a conversion of 80 percent. Which digits end a chain?
3. The last chain had 60 units. Does this change the chance that the next one is short?
4. Two friends each draw one chain. One has 3 units, and the other one has 41. Who made a mistake?
:::
