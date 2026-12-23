---
title: Read the bottle
---

Now the machine may work. We give it the recipe of @ex:eqc-recipe, and it answers with a page of numbers. A page of numbers is no answer yet. This section turns it into three sentences.

## Fifteen amounts {#sec:eqc-read}

```text
$ go run ./F5/cmd/09-well
stone   put in, mmol/L
H+           4.7
Ca+2         2.0
CO3-2        4.2
PO4-3        0.1
NH3          0.2

pH 7.60 after 14 steps
H+        2.51e-05 mmol/L
Ca+2          1.84 mmol/L
CO3-2      0.00723 mmol/L
PO4-3     7.45e-07 mmol/L
NH3        0.00437 mmol/L
OH-       0.000399 mmol/L
HCO3-         3.86 mmol/L
CO2          0.218 mmol/L
HPO4-2      0.0414 mmol/L
H2PO4-      0.0167 mmol/L
H3PO4     6.16e-08 mmol/L
NH4+         0.196 mmol/L
CaHCO3+     0.0909 mmol/L
CaCO3       0.0223 mmol/L
CaHPO4      0.0419 mmol/L

calcium with a partner: 7.8 percent
ionic strength: 5.87 mmol/L
sum of the charges: 0.0000 mmol/L
```

(The program also prints the miss after each step, which you know from @fig:eqc-steps.)

::: example ex:eqc-well (What is in the well water?)
Go through the page in an order that tells you something.

*First, is it possible?* All amounts are above zero. The stones add up: for calcium $1.845 + 0.091 + 0.022 + 0.042 = 2.000$. The charges add up to zero.

*Second, the pH.* It is 7.60. The water is a little basic.

*Third, the large ones.* $\ce{HCO3-}$ has 3.86 of the 4.2 mmol/L of all carbonate, that is 92 percent. $\ce{CO2}$ has 0.218, about 5 percent. The true $\ce{CO3^{2-}}$ has only 0.007 mmol/L. So "carbonate" is the name of the family, and the ion with this name is rare here.

*Fourth, the calcium.* 1.845 of 2.0 mmol/L are free. The other 7.8 percent have a partner.

*Fifth, the ammonium.* Nearly all of it is $\ce{NH4+}$. The $\ce{NH3}$, which you could smell, has 0.0044 of 0.2 mmol/L, about 2 percent. In water with a higher pH it would be more.
:::

::: figure fig:eqc-fifteen {fig=f5-09-fifteen-bars width=0.95}
The 15 amounts on a logarithmic axis, sorted. The largest is sixty million times the smallest. On a plain axis you would see four of them.
:::

The amounts reach over nearly eight powers of ten. This is common in chemistry, and it is another reason why the logarithm is the right scale. It is also a warning. A species with a small amount can still matter. The $\ce{H+}$ is the third from the end, and the pH is made of nothing else.

::: figure fig:eqc-three-sentences {fig=f5-09-three-sentences width=1}
The answer as one person says it to another. Three sentences carry more than 15 numbers.
:::

## Two phosphates and a pencil {#sec:eqc-two-phosphates}

Before you trust a program with 15 species, give it one whose answer you know.

::: example ex:eqc-phosphate (Two salts of one acid)
(a) A solution has 25 mmol/L of $\ce{NaH2PO4}$ and 25 mmol/L of $\ce{Na2HPO4}$. (b) Another one has only 50 mmol/L of $\ce{NaH2PO4}$. What are the pH values?

(a) By hand: the reaction between the two is $\ce{H+ + HPO4^{2-} <=> H2PO4-}$, and by our table its constant is $19.553 - 12.346 = 7.207$. If both amounts are equal, the pH is 7.207. The program with the stones $\ce{H+}$ and $\ce{PO4^{3-}}$ and the totals 75 and 50 mmol/L says 7.21 too.

(b) By hand it is harder. $\ce{H2PO4-}$ can give an $\ce{H+}$ away or take one. The middle between both constants is $(2.168 + 7.207)/2 = 4.69$. The program says 4.72. The rule of the middle is a little off, because part of the $\ce{H+}$ is free and the rule forgets it.
:::

(The number 2.168 is $21.721 - 19.553$, the constant of $\ce{H3PO4}$.) Such a test takes a minute. It would find a wrong sign, a wrong constant and a program that calls the wrong stone $\ce{H+}$.

::: figure fig:eqc-phosphate-shares {fig=f5-09-phosphate-shares width=0.95}
The four phosphates against the pH, each as a share of all phosphate, from the constants of the table. Where two neighbours cross they are equal, and the pH there is the constant between them. Computed.
:::

## Drip the acid {#sec:eqc-drip}

With a program you can ask what happens *if*. Pour a little acid into the well water. Each millimole of $\ce{HCl}$ adds one millimole to the total of $\ce{H+}$. The chloride does nothing else than to carry the charge. So change one number, solve again, and do it for ten or twenty amounts of acid.

::: figure fig:eqc-drip {fig=f5-09-drip-the-acid interactive=drip-the-acid width=1}
The well water with more and more acid. The pH falls slowly at first, because HCO₃⁻ takes the H⁺ and becomes CO₂. When the HCO₃⁻ is used up, at a bit more than 4 mmol/L, it falls fast. In the web edition you add the acid yourself. Computed, for a closed bottle from which no gas escapes.
:::

At 2 mmol/L of acid the pH is still 6.33. At 4 it is 4.79, and at 4.5 it is 3.40. So this water resists for a long time and then not at all. A lake in limestone and a lake in granite differ in just this point. The rain that hurts one of them is hardly noticed by the other.

And see what happened to the pairs with calcium. They fall apart, from 7.8 percent to nearly nothing, though nobody touched the calcium. The acid took away their partners.

::: figure fig:eqc-check-read {fig=f5-09-check-read width=0.9}
For the check: six amounts of another bottle, on a logarithmic axis. Invented.
:::

::: check chk:read-the-bottle
1. Which species is the third largest in @fig:eqc-check-read, and how many times larger is the largest?
2. The pH of the well water rises to 8.6 while the total of $\ce{NH3}$ stays. How much $\ce{NH3}$ is there, roughly?
3. Someone reads the page and says: "There is no $\ce{H3PO4}$ in the water." Is that right?
4. In which way does the total of $\ce{H+}$ change when you add 1 mmol/L of $\ce{NaOH}$ to the well water? And does the pH change more or less than in pure water?
:::
