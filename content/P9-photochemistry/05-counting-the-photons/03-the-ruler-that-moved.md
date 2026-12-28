---
title: The Ruler That Moved
---

Somebody has to begin. If each yield is measured against another one, where does the first come from? And what happens if it was wrong?

## A reaction that counts light {#sec:qyd-actinometer}

There are two ways to count photons.

*With a detector.* A black plate gets warm in the light, and the heat can be measured. Or a photodiode gives a current. A detector of the best kind is compared with an instrument of a national institute, and then its power in watts is known. Divide by the energy of a photon, and you have photons.

*With a reaction.* The light goes into a solution that changes, and somebody counts the product.

::: definition def:qyd-actinometer (Actinometer) {lean="none: a definition, with nothing to prove"}
An **actinometer** is a system that tells how many photons it has taken. A *chemical* actinometer is a reaction with a known quantum yield. The number of product molecules divided by this yield is the number of photons.
:::

The word is older than the use that we make of it. John Herschel had one for the light of the Sun, and instruments for sunlight are still called so [@wikipediaactinometer2026]. In photochemistry the word mostly means the reaction.

::: figure fig:qyd-physical-chemical {fig=p9-05-physical-or-chemical width=1}
Two ways to count photons. Each has a weak side, and each is used to test the other one.
:::

Why would anybody take a reaction, when there are detectors? Because a flask is not a flat plate. It is round, it stands in a bath, it has walls that throw light back, and the light comes from several sides. A liquid in the same flask meets exactly the light that your reaction will meet. It adds up all of it over the whole time, and it does not care where the light came from.

## A short list of counters {#sec:qyd-counters}

::: figure fig:qyd-timeline {fig=p9-05-a-century-of-counters width=1}
Papers on chemical counters of photons. Each one stands here because we have read at least its abstract. Older ones exist.
:::

One counter has been used more than all others, the salt potassium ferrioxalate. It holds iron(III), and in light the iron becomes iron(II). C. A. Parker tried it in 1953 and found it some hundreds of times more sensitive than the counter that was in use before, one with uranium [@parker1953]. In 1956 he and C. G. Hatchard published its yields at twelve wavelengths, from 254 to 578 nm [@hatchard1956]. Since then photochemists have leaned on this paper. We tell of it here as data, with a name, a year, a wavelength, a yield and a doubt. How such work is done belongs to a laboratory with a teacher.

How can one know its yield? In the end by comparing it with a detector. In 1964 J. Lee and H. H. Seliger did this at 366 nm. They found 1.26 ± 0.03, against a detector that turns light into warmth. Such detectors were compared at two other laboratories, to be sure that they judge all colours alike [@lee1964].

Does the 1.26 disturb you? More than one iron ion for one photon! The books can explain it. A photon changes one iron ion, and in the same step a piece of carbon dioxide with an extra electron comes loose [@straub2018]. This piece can hand its electron to another iron ion. So the equation for the whole has *two* irons for one photon [@bolton2011]. The yield lies between one and two because the second step does not always happen. You know this pattern from the methyl radicals of Section 1.

## From 1.25 to 1.39 {#sec:qyd-from-to}

At 366 nm the number has stood well. At the short end it has not.

For many years everybody who worked with light of 254 nm took 1.25 for the ferrioxalate counter [@bolton2011]. Then in 2008 S. Goldstein and J. Rabani published a new measurement and found 1.40 ± 0.03. In 2011 J. R. Bolton and co-workers did it a third time at the National Institute of Standards and Technology in the United States. They had a laser with a colour that can be chosen, and a detector whose power was known to a tenth of a percent.

::: figure fig:qyd-ruler-moves {fig=p9-05-ruler-moves width=1}
Yields of iron(II) from the ferrioxalate counter, as published. Two results at one wavelength stand side by side. The value of 1956 stands below all later ones near 254 nm. The point at 366 nm of 1964 is far away in colour and is not touched by the change.
:::

| Wavelength in nm | Yield of iron(II) | Who and when |
| ---: | --- | --- |
| 240 | 1.45 ± 0.03 | Goldstein and Rabani 2008 |
| 240 | 1.42 ± 0.01 | Bolton and co-workers 2011 |
| 253.0 | 1.38 ± 0.03 | Bolton and co-workers 2011 |
| 253.7 | 1.25 | Hatchard and Parker 1956 |
| 253.7 | 1.40 ± 0.03 | Goldstein and Rabani 2008 |
| 255.3 | 1.40 ± 0.02 | Bolton and co-workers 2011 |
| 253.7 | 1.39 ± 0.02 | recommended in 2011 |
| 365.6 | 1.26 ± 0.03 | Lee and Seliger 1964 |

Table: One counter in four pieces of work. The first seven rows are as given in the paper of 2011 [@bolton2011], and the last one is from its own abstract [@lee1964].

So the ruler had moved by $1.39/1.25 = 1.112$, or 11 percent.

Now think of all the yields that were measured against it. A chemist in 1975 found some product and compared it with iron(II). She divided the iron by 1.25 to get the photons. The true number of photons was smaller, because each photon makes *more* iron than she thought. She had the right number of product molecules and too many photons under the line.

::: example ex:qyd-moved-ruler (An old result and a new ruler)
*The question.* A yield of 0.80 at 254 nm was measured against the counter with 1.25. What is it with 1.39?

*Compute.* In @eq:qyd-relative the reference stands as a factor in front: $\Phi = \Phi_\mathrm{ref} \times (\text{what was measured})$. What was measured does not change. So
$$ \Phi_\mathrm{new} = \qty{0.80}{} \times \frac{\qty{1.39}{}}{\qty{1.25}{}} = \qty{0.89}{} . $$

*Look back.* The result grew, and nobody touched the old flask. Many people guess that it shrinks: "the reference got more, so there is less for the others". But the reference is no rival. It is the ruler. If a ruler turns out to be longer than was written on it, then everything that was measured with it is longer too.
:::

::: figure fig:qyd-all-results {fig=p9-05-all-results-move-with-it width=1 interactive=all-results-move-with-it}
Ten invented yields that were all measured against the same reference. In the reader you move the reference. All ten go up by the same *factor*, so the large ones go up by more. The order never changes, and no ratio of two of them does.
:::

@fig:qyd-all-results has the answer to both of your predictions. The value goes up, and "twice as large" stays twice as large. That is a comfort. A paper that says "the reaction with a methyl group is twice as good as without" loses nothing. A paper that says "nine of ten photons do it" may have to say ten of ten.

There is a lesson in the size of the doubt too. The paper of 2011 gives ± 0.02 for its recommended value, and this is 1.4 percent. The step from 1.25 to 1.39 is seven times as large as this doubt. The doubt that people write behind a number covers what they know about. A step like this one comes from something that nobody knew about.

## What an author can do {#sec:qyd-author}

You cannot foresee that your ruler will move. But you can make the repair easy for a reader who comes in fifty years. Write down the reference, its yield, its wavelength and where you took it from. Then one multiplication brings your work up to date.

And when you read an old paper, ask three questions before you repair anything. Was this reference used at all, or a detector? At which wavelength? Which value for the reference did they take?

::: figure fig:qyd-check-old {fig=p9-05-check-old-paper width=1}
For @chk:qyd-old-paper. Four invented results from old papers.
:::

::: check chk:qyd-old-paper
1. Which of the four results in @fig:qyd-check-old have to be corrected, and what are the new values?
2. One of the corrected yields comes out above one. The event is a first step that can happen once for each photon. What do you conclude?
3. Somebody says: "The new value is 11 percent larger, so all yields of that time are 11 percent too small." Name two things that are wrong in it.
:::
