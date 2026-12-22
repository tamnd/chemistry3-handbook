---
title: A sample that knows itself
---

A trial shows how far laboratories differ. It does not show where the truth is, because the houses can share an error. And you cannot call twenty other laboratories each time you doubt your own work. Is there a way to test yourself, in your own room and on an ordinary Tuesday?

There is, and you have used it since the first page of this chapter. The tablets of the trial came with a value that NIST knew before. You can buy the same powder.

::: definition def:man-reference-material (Reference material) {lean="none: a definition of a thing, with nothing to prove"}
A **reference material** is a substance or a mixture that is the same in every bottle and does not change on the shelf. Certain quantities in it are known well enough to test a method with them.

If it comes with a *certificate* that states each value with its uncertainty and says how it was found, it is a [certified reference material]{.idx}.
:::

@fig:man-reference-material shows such a bottle.

::: figure fig:man-reference-material {fig=f3-11-reference-material width=1}
A bottle and its paper. The five lines of the paper are the five questions that you should ask of every known sample. The numbers are those of the iodine in the tablets [@phillips2016, pages 4 and 6].
:::

The paper is worth more than the powder. Five things must stand on it: what is inside, how sure one is, how it was measured, how much you must weigh out, and how to keep it. "How it was measured" is the heart. For a certified value NIST uses two methods that work in different ways, or results from other laboratories, or both [@phillips2016, page 4]. Two methods that have little in common have few errors in common.

## The test {#sec:man-the-test}

How do you use such a bottle? You treat it like any other sample, from the first step to the last (@sec:tru-known-value). At the end you have your value $x$ with its uncertainty $u$, and the paper gives $x_0$ with its uncertainty $u_0$. If all is well, the distance between the two is not much larger than its own uncertainty,
$$ |x - x_0| \le 2\sqrt{u^2 + u_0^2}. $$ {#eq:man-known-bottle}
The 2 is for about 95 cases in 100. Certificates often print a range for 95 percent. Then $u_0$ is about half of it. @fig:man-known-bottle-test shows the test for two laboratories.

::: example ex:man-known-bottle (Two laboratories take the test)
The tablets have $x_0 = 130.9$ mg/kg with $\pm 6.5$ for 95 percent, so $u_0 = 3.3$ mg/kg.

*L118* finds 141.0. Suppose that it takes the scatter of its three results as its whole uncertainty, $u = 1.0/\sqrt{3} = 0.6$ mg/kg. The distance is 10.1, and the limit is $2\sqrt{0.6^2+3.3^2} = 6.7$ mg/kg. It fails.

*L123* finds 131.3 with $u = 10.7/\sqrt{3} = 6.2$ mg/kg. The distance is 0.4, and the limit is $2\sqrt{6.2^2 + 3.3^2} = 14$ mg/kg. It passes.

What does L118 do now? It has found something that no number of repeats could tell it: about 10 mg/kg too much. It can search for the cause. Or it can say honestly that its uncertainty is larger than 0.6. What it must not do is to subtract 10 from every result from now on, without knowing where the 10 come from.
:::

::: figure fig:man-known-bottle-test {fig=f3-11-known-bottle-test width=0.95}
The test of @ex:man-known-bottle in a picture. The band is the certified value with its standard uncertainty, 3.3 mg/kg. Each bar is one standard uncertainty of a laboratory, from its own repeats. A long bar helps to pass, but it is a poor thing to be proud of. Data: [@phillips2016, Table 2 and page 6].
:::

The picture also shows a weakness of the test. Whoever claims little passes easily. L123 can be wrong by 14 mg/kg and still pass. So a known bottle tells you if you keep your promise. It does not tell you if the promise is good enough for the customer.

## A score {#sec:man-score}

For the customer there is another yardstick. Fix *before the trial* how far a good laboratory may be off, a width $\sigma$. Then the *score* of a laboratory is its distance in this unit:
$$ z = \frac{x - x_0}{\sigma}. $$ {#eq:man-score}
Below 2, on either side, nobody asks. Between 2 and 3 it is a warning. Above 3 the laboratory has to look for the cause. Where does the width come from? NIST takes it from the range of its certificate [@phillips2016, page 4]. A large testing scheme for food in the United Kingdom takes it from the rule of Horwitz, with changes at the two ends [@horwitz2006, page 1107]. For the tablets this is 7.7 percent of 131, so $\sigma = 10$ mg/kg. @fig:man-score has the scores.

::: figure fig:man-score {fig=f3-11-score width=0.95}
The scores of the eleven laboratories, with the width that the rule of Horwitz gives, 10 mg/kg. The lines stand at 2 and at 3. Computed from [@phillips2016, Table 2 and page 6].
:::

Eight laboratories lie inside. L139 and L103 have scores of $-2.8$ and $-2.6$, and L137 has 7.3. The width decides here. With the certified range of 6.5 mg/kg in place of the 10, the scores of L139 and L103 fall below $-3$ too. So never read a score without its $\sigma$.

## The method, or the house? {#sec:man-method-or-house}

When all laboratories use the same method, a trial and a known bottle together can tell apart the two places where an error can sit. Look at @fig:man-method-against-laboratory. Six laboratories measured the same known sample with two methods.

::: figure fig:man-method-against-laboratory {fig=f3-11-method-against-laboratory width=1}
Six simulated laboratories, one known sample, two methods. Each dot is the mean of one laboratory, and a thin line joins the two dots of the same house. The green line is the known value.
:::

With method A the laboratories scatter, but around the known value. These are errors of the houses. With method B they agree closely, and all of them are too low. That is an error of the method, and it goes with the method into each house. Without the known value you would have chosen B.

This is why the last line of the table in @sec:man-one-report had a condition. The mean of many laboratories comes near to the truth only if their errors do not share a direction.

## Back to one kilogram {#sec:man-chain}

How does the paper know? NIST had to weigh its samples on a balance, and somebody had tested the balance with weights. Those weights were compared with better ones. If you ask on, you walk up a chain, and @fig:man-chain-to-the-kilogram shows it for the scale in your kitchen.

::: figure fig:man-chain-to-the-kilogram {fig=f3-11-chain-to-the-kilogram width=1}
From a kitchen scale back to the kilogram, for a weight of 100 g. Each step is tested with the one above it. The number is how far a weight of this class may be off [@oimlr1112004, Table 1]. Above the best weights stand the standards of a country, and the Planck constant (@sec:usi-fix-the-number).
:::

Each weight in the chain is about three times better than the one that it tests. That is enough. By the squares of the uncertainties, a standard that is three times better adds only $\sqrt{1 + 1/9} = 1.05$, or 5 percent, to the uncertainty of the next step. The chain has a name, [traceability]{.idx}: from your result there is an unbroken way to the definition of the unit, and the uncertainty of each step is known.

A chemist needs two such chains. One goes to the kilogram. The other goes to a pure substance, because a balance cannot tell iodine from salt. The reference material brings both to your bench, in one bottle.

::: check chk:a-sample-that-knows-itself
1. You find 0.081(3) mg/kg of cadmium in the chocolate of NIST. The certificate says 0.0734 ± 0.0077 for 95 percent. Do you pass?
2. A laboratory tests itself each week with the same known sample. Why does it not use the average of last year's own results as the known value?
3. A laboratory finds 124 mg/kg in the tablets. Give its score with $\sigma = 10$ and with $\sigma = 6.5$.
4. You have a kitchen scale and no weights. Which known sample could you use?
:::
