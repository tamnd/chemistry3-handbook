---
title: The way back up
---

During a long night nobody brings sugar, and some cells still need it. Red blood cells live on glucose only. The liver then builds new glucose from pyruvate, from lactate and from the carbon of some amino acids.

::: definition def:trf-gluconeogenesis (Gluconeogenesis) {lean="none: a definition of a pathway"}
**Gluconeogenesis** is the pathway that builds glucose from pyruvate or from substances that can become pyruvate or oxaloacetate. In our body it runs mainly in the liver, and to a smaller part in the kidney [@wikipediagluconeogenesis2026].
:::

The name has three Greek parts: *sweet*, *new* and *origin*.

## Why not run glycolysis backwards? {#sec:trf-not-backwards}

An enzyme works in both directions. Why not send the ten steps back? Look at the size of the hill. For this chapter we take the amounts with which a well-known model of a liver starts [@konig2012]. Most of them were measured in the livers of rats. With them the whole road down, from one glucose to two pyruvate, has $\Delta G = -113.7$ kJ/mol. So the same road upwards would have +113.7 kJ/mol. Nothing runs up such a hill.

Three steps make nearly the whole hill: steps 1, 3 and 10. The other seven together have only −5.3 kJ/mol. They are near rest, and a small shift of the amounts turns them round. So the way up needs new roads at three places only (@fig:trf-seven-shared).

::: figure fig:trf-seven-shared {fig=b2-13-seven-shared-three-round width=1}
The road down on the left and the road up on the right. Seven steps are the same for both, and the same enzymes do them in both directions. At three places the way up has its own enzymes.
:::

## Three ways round {#sec:trf-three-round}

*At the bottom: from pyruvate to phosphoenolpyruvate.* This is the hardest place, and it takes two steps. First a CO₂ is joined to pyruvate, and an ATP pays for it. The product is oxaloacetate. Then the same CO₂ leaves again, and a GTP gives its phosphate to the oxygen (@fig:trf-carbon-dioxide-handle). GTP is ATP with another base, and its phosphates are worth the same.

::: figure fig:trf-carbon-dioxide-handle {fig=b2-13-carbon-dioxide-as-a-handle width=1}
Pyruvate gets a CO₂ and loses it again. While it leaves, its electrons go to the C=C bond, and the oxygen takes the phosphate. The carbon that came is the carbon that leaves.
:::

Why take a CO₂ and give it back? It is a handle. Pyruvate holds its phosphate-bearing form, the enol, badly. To get there one must take a proton from a carbon, and that is hard. Oxaloacetate loses CO₂ instead, and the two electrons of that bond make the C=C bond at once. The first enzyme carries the CO₂ on a long arm with the vitamin biotin at its end [@wikipediapyruvatecarboxylase2026].

*In the middle: from fructose 1,6-bisphosphate to fructose 6-phosphate.* Here water takes the phosphate off. The enzyme does not make ATP from it. This is the whole trick: glycolysis put the phosphate on with ATP, and gluconeogenesis takes it off with water. So both directions run downhill, each on its own road.

*At the top: from glucose 6-phosphate to glucose.* Water takes the phosphate off once more. Muscle does not have this enzyme. It keeps its sugar. Liver has it, and so the liver can give glucose to the blood.

Now add all steps from two pyruvate to one glucose:
$$ 2\,\text{pyruvate} + 4\,\mathrm{ATP} + 2\,\mathrm{GTP} + 2\,\mathrm{NADH} + 6\,\mathrm{H_2O} \rightarrow \text{glucose} + 4\,\mathrm{ADP} + 2\,\mathrm{GDP} + 6\,\mathrm{P_i} + 2\,\mathrm{NAD^+} + 2\,\mathrm{H^+}. $$ {#eq:trf-way-up}

The books close, as they did for the way down:

| Book | In | Out |
| --- | --- | --- |
| Carbon | 2 pyruvate, 6 C | glucose, 6 C |
| Electrons | 2 NADH, 4 electrons | in glucose, 4 electrons |
| Phosphate | 4 ATP and 2 GTP, 6 spent | 6 free phosphates |
| Gibbs energy | six phosphates split, −283.4 kJ/mol | hill climbed, +208.5 kJ/mol; left over −74.9 kJ/mol |

The hill has 208.5 here and not 113.7, because no ATP is counted in it. The way down saves a part of the fall in 2 ATP: $113.7 + 2 \times 47.4 = 208.5$.

The 6 phosphates of the way up stand against 2 ATP that the way down makes. Down is cheap, up is dear.

## Both roads run downhill {#sec:trf-both-downhill}

Here is the surprise. Take the *same* liver, with the *same* amounts at the same moment. Compute both roads.

| Place | On the way down | On the way up |
| --- | --- | --- |
| Glucose and glucose 6-phosphate | −29.5 | −17.8 |
| Fructose 6-phosphate and its bisphosphate | −19.8 | −27.6 |
| Phosphoenolpyruvate and pyruvate, twice | −59.0 | −34.8 |
| The seven shared steps | −5.3 | +5.3 |
| Whole road | −113.7 | −74.9 |

The numbers are in kJ/mol for one glucose, each for the reaction of its road, with all ATP and GTP in it. The sums were made before the rounding. The start values of the model do not fit together for each single shared step, so we give only their sum.

::: figure fig:trf-stairs {fig=b2-13-stairs-up-and-down width=1}
The same amounts in one liver, and two roads. Left: from glucose to pyruvate. Right: from pyruvate to glucose. Both fall. The shared steps are nearly level in both. Computed.
:::

Look at @fig:trf-stairs. Both roads fall steeply, at the same moment. So $\Delta G$ does *not* choose between them.

Be careful with the seven shared steps. Each of them has one net direction at one moment. With these amounts they lean down a little, and a net flow up needs a small shift first. But at the three places two different reactions stand side by side, and *both* run downhill. Nothing in the Gibbs energy stops them from running together. The answer to the question of this chapter must lie in the enzymes: which of them are open.

## The price of the circle {#sec:trf-circle}

::: example ex:trf-circle (One round for nothing)
One glucose goes down to two pyruvate, and the two pyruvate go up to glucose again. What has changed? How much heat is the most that ATP and GTP can lose here without work, counted as Gibbs energy in our liver?

*Solution.* Down: 2 ATP and 2 NADH are made. Up: 4 ATP, 2 GTP and 2 NADH are used. The two NADH cancel, and so do glucose and pyruvate. What is left is
$$ 2\,\mathrm{ATP} + 2\,\mathrm{GTP} + 4\,\mathrm{H_2O} \rightarrow 2\,\mathrm{ADP} + 2\,\mathrm{GDP} + 4\,\mathrm{P_i} + 4\,\mathrm{H^+}. $$
In this liver ATP gives −47.4 kJ/mol and GTP −46.9 kJ/mol. Together $2 \times (-47.4) + 2 \times (-46.9) = -188.6$ kJ/mol.

*Check.* The two roads of the table give $-113.7 - 74.9 = -188.6$ kJ/mol. The same number came in two ways. The three places give it by themselves, for the shared steps cancel. So three small circles, one at each place, cost as much as the whole round.
:::

::: figure fig:trf-idle-circle {fig=b2-13-idle-circle width=1}
Both roads open. The sugar goes round and comes back unchanged. Four phosphates go in at one side for each round, and only heat comes out.
:::

Such a round trip is called a [futile cycle]{.idx}. The name is a little unfair. A small round trip at step 3 does happen in cells, and it has a use: when both enzymes run a little, a small change of each makes a large change of the difference. Some animals warm themselves with such a circle [@wikipediafutilecycle2026]. But a full round trip in the liver would only burn its ATP.

The cell avoids it with a simple rule. *One sign works on both roads, in opposite directions.* Acetyl-CoA says "there is much fuel": it opens the first step of the way up and closes step 10 of the way down. Citrate opens the way up in the middle [@wikipediagluconeogenesis2026]. A small sugar with two phosphates, fructose 2,6-bisphosphate, is the strongest opener of step 3 [@wikipediapfk2026]. It lies on no road at all. It is made only to be a sign, and a hormone sets its amount. @sec:trf-one-acid shows how.

::: figure fig:trf-check-way-up {fig=b2-13-check-way-up width=1}
Four lines about the way up from two pyruvate to one glucose. One of them is wrong.
:::

::: check chk:trf-way-up
Look at @fig:trf-check-way-up. (a) Which line is wrong, and what must it say? (b) Why does a muscle not give glucose to the blood, although it has much glucose 6-phosphate? (c) A friend says: "The way up runs, so the way down must have a positive $\Delta G$ at this moment." What is wrong?
:::
