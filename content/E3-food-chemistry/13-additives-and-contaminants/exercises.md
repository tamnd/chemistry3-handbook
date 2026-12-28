---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Where a problem says "made up", the numbers are ours and nobody has measured them. All of this happens on paper. No answer says what somebody should eat or drink.

## First steps

::: exercise exr:enm-soup {level=1 kind=context}
@fig:enm-problem-label shows the label of a made-up soup. Name each additive and its job. Which one is for the eye, and which one is for the spoon that stays standing in the soup?
:::

::: figure fig:enm-problem-label {fig=e3-13-problem-label width=1}
For @exr:enm-soup. The label of a soup from a packet. Invented.
:::

::: exercise exr:enm-one-glass {level=1 kind=computation}
A glass of 250 mL holds 100 mg of acesulfame K in a litre (made up). A person has 50 kg. Which share of the limit of 15 mg for each kilogram and day is in the glass? Which share was it before April 2025, when the limit in the European Union was 9 mg?
:::

::: exercise exr:enm-three-ph {level=1 kind=computation}
Which share of benzoic acid is whole at pH 3.5, 4.5 and 6.5? The $\mathrm{p}K_\mathrm{a}$ is 4.20. By which factor does the share fall from the first to the last? Which of the three foods has to be a sour one for the acid to be of use?
:::

::: exercise exr:enm-eight-cases {level=1 kind=context views=true}
Sort these eight into additive, residue, contaminant and fraud. Say which of the two questions of @fig:enm-four-words decides it.

- A: Copper on a grape, left from a spray against mildew.
- B: Copper in a soup, from an old pot.
- C: Beetroot red in a yoghurt, named on the label as E162.
- D: Beetroot red in old meat, so that it looks fresh, and nothing on the label.
- E: A medicine for cows, in milk, a trace of it.
- F: Water in milk, sold as milk.
- G: Aflatoxin in a nut.
- H: Vitamin C in a sausage, named as an antioxidant.

Draw the case C in three views: what one sees in the cup, what the molecules do, and what stands on the label.
:::

## Two ideas at once

::: exercise exr:enm-child {level=2 kind=computation}
How much aspartame is the limit of 40 mg/kg for a child of 20 kg? How many cans with 180 mg each reach it, and how many for a person of 60 kg? Now think of a law that says "2400 mg for everybody" instead. Whom does it fail, and by how much?
:::

::: exercise exr:enm-few-animals {level=2 kind=data}
In a study no animal of a group shows the harm. @fig:enm-problem-few tells how likely this is, although the substance *does* harm a part of all animals.

1. The substance harms one animal in ten. How likely is it that a group of 10 shows nothing? And a group of 50?
2. Up to which share of harmed animals can a group of 10 miss the harm with a chance of 5 percent or more?
3. A committee has only the study with 10 animals. What would you change in @eq:enm-limit, and in which direction?
:::

::: figure fig:enm-problem-few {fig=e3-13-problem-few-animals width=1}
For @exr:enm-few-animals. The chance that a group shows no harm, against the share of all animals that would be harmed. Computed.
:::

::: exercise exr:enm-mean-of-ten {level=2 kind=data}
Read the ten samples of @fig:enm-ten-samples. Compute the mean and the median. A report has room for one number. What does each of the two hide? Write the sentence that you would put into the report instead.
:::

::: exercise exr:enm-two-jars {level=2 kind=computation views=true}
Two jars of the study from Lebanon [@elhawari2021]. Jar 3: honey −16.0 ‰, protein −23.7 ‰. Jar 28: honey −22.4 ‰, protein −24.4 ‰.

1. Compute the share of the second sugar in both.
2. The value of a honey is uncertain by 0.2 ‰, that of the protein by 0.4 ‰. Is jar 28 above the line of 7 percent for sure?
3. Draw jar 3 in three views: the jar, a hundred sugar molecules of two origins, and the balance on a line from −25 to −10 ‰.
:::

::: exercise exr:enm-no-vinegar {level=2 kind=context}
A factory makes a sour sauce with vinegar and a little of a salt of benzoic acid. Customers find it too sour. The factory takes out half of the vinegar, the pH goes from 3.6 to 4.6, and the preservative stays as it is. After some months jars come back with yeast in them. What went wrong? Name two ways to repair it, and what each one costs.
:::

::: exercise exr:enm-check-a-sentence {level=2 kind=context}
On a packet stands: "Free of E numbers, so it is healthier." Take the sentence apart. What does the first half tell you for sure? What would you have to know for the second half? Write a sentence for the packet that is true.
:::

## A longer way

::: exercise exr:enm-miss-them-all {level=3 kind=derivation views=true}
A sack has $N$ grains, and $b$ of them are bad. You take $n$ grains and put none back.

1. Derive the chance $P_0$ that no bad grain is among them.
2. For $N = 1000$, $b = 10$ and $n = 20$ compare it with $0.99^{20}$. Why are the two so close, and which one is a little smaller?
3. How many grains must you take so that the chance to miss them all is below 5 percent? Use $0.99^n$ first, and say in which direction the true number lies.
4. Draw the sack as a sheet of squares, as a list of grains, and as a formula. What does each of the three show best?
:::

::: exercise exr:enm-colour-in-sweets {level=3 kind=estimation}
How much food colour is in all the sweets that a country with 80 million people eats in a year? Estimate how many kilograms of sweets a person eats, which part of them is coloured, and how much colour is in a kilogram. State each guess, and give the answer as a power of ten. Would it fill a cup, a bath or a lorry?
:::

::: exercise exr:enm-acrylamide-which {level=3 kind=context}
Is the acrylamide in a crust an additive, a residue, a contaminant, or nothing of all this? Argue with the definitions @def:enm-food-additive and @def:enm-contaminant, word by word. Then think of these two cases. A cook browns the potatoes on purpose because guests like it. A factory changes its potatoes so that less of it forms. Does the word change?
:::

::: exercise exr:enm-two-committees {level=3 kind=data}
Two offices, two sweeteners, in mg for each kilogram and day.

| Sweetener | European Union | United States |
| -------------------- | ---------------------- | ------------ |
| aspartame | 40 | 50 |
| acesulfame K | 9 until 2025, then 15 | 15 |

The values are from [@efsaaspartame2026; @fdasweeteners2025].

1. In 1981 a committee divided 4000 mg by 100. Which number comes out if a committee starts from another study or takes another factor? Give two pairs that lead to 50.
2. A newspaper writes: "One of them must be wrong." Write an answer in four sentences.
3. What did the raise from 9 to 15 change in the substance?
:::

::: exercise exr:enm-method-limit {level=3 kind=estimation}
A method for aflatoxin has to see 0.1 µg/kg. A laboratory takes 25 g out of a ground sample, brings all of the poison into 1 mL of a liquid, and puts 10 µL of this into the machine. How many molecules reach the machine? Compare the number with the molecules in one gram at the limit of @ex:enm-aflatoxin. Which step of the whole way, from the ship to the machine, makes the largest error?
:::
