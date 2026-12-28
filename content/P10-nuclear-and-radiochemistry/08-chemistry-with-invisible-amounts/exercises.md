---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. All samples are invented unless a source stands beside them. No problem asks for a substance: a pencil is enough.

## First steps

::: exercise exr:inv-iodine-atoms {level=1 kind=computation}
**A thousand clicks of iodine.** A sample holds 1.0 kBq of iodine-131, with a half-life of 8.025 days.

1. How many atoms of iodine-131 are in it?
2. What do they weigh?
3. How many atoms are in 1 µg of plain iodine-127? Compare them with question 1.
:::

::: exercise exr:inv-technetium {level=1 kind=computation}
**A tube of technetium.** In 5.0 mL of water there is 1.0 MBq of technetium-99m. The half-life is 6.007 h.

1. What is the concentration?
2. What is it a day later?
3. Each technetium-99m atom that has gone off has become technetium-99, which is still technetium. What does the *chemistry* of the tube notice of the day?
:::

::: exercise exr:inv-which-vessel {level=1 kind=context views=true}
**Which wall can take it?** @fig:inv-problem-vessels shows three things that touch the water, with their wet surface. Three solutions hold $10^{12}$, $10^{16}$ and $10^{18}$ ions of a metal.

1. Compute the seats of each surface with $4.9 \times 10^{14}$ per square centimetre.
2. Make a table with three rows and three columns, and write "yes" where the wall *could* take all ions.
3. Draw the case of $10^{16}$ ions in the small bottle in the third view, as a share.
4. Does "could" mean "does"?
:::

::: figure fig:inv-problem-vessels {fig=p10-08-problem-three-walls width=1}
For @exr:inv-which-vessel. Three surfaces in touch with water.
:::

::: exercise exr:inv-four-steps {level=1 kind=computation}
**Two percent, four times.** In each step of a separation 2 percent of the companion stay with the sample, and 2 percent of the sample are lost.

1. What share of the companion is left after four steps?
2. What share of the sample is left?
3. At the start the companion was a hundred times as active as the sample. How do the two compare at the end?
:::

## Two ideas at once

::: exercise exr:inv-cover-the-wall {level=2 kind=estimation}
**Write the book.** The table of Section 1 has no row for walls. Write one.

1. Take a bottle from your kitchen that you know well. Estimate the surface that its content touches, and from it the number of seats.
2. How many moles of a metal ion would take all of them? How many micrograms of barium is this (137 g/mol)?
3. A chemist wants the plain ions to outnumber the seats by a hundred. How much barium is that? Could a kitchen balance feel it?
4. Which of your numbers is the weakest?
:::

::: exercise exr:inv-gap-in-the-books {level=2 kind=data}
**A gap in the books.** Three students let the same solution with 5,000 counts per minute run through a filter into a beaker. All counts are corrected for decay. The doubt of each count is about 50.

| Student | Filter | Beaker, water | Beaker, wall |
| :--- | ---: | ---: | ---: |
| Ann | 1,210 | 3,390 | 380 |
| Binh | 1,190 | 3,420 | not measured |
| Chi | 1,220 | 2,900 | 370 |

1. Whose books close?
2. How much would Binh have found on the wall, if he had looked?
3. Something happened to Chi. How large is it, and is it more than chance?
4. Name two places where Chi should look.
:::

::: exercise exr:inv-the-other-way-round {level=2 kind=derivation}
**The other way round.** Now the *sample* is active and has the unknown mass $m$. You add a mass $m_\mathrm{p}$ of the plain substance.

1. Start from "no mark is lost" and derive $m$ from the activities for each mass before and after, $\mathcal{A}_0$ and $\mathcal{A}_\mathrm{m}$.
2. An active sample shows 6,000 counts per minute for each milligram. After 50 mg of plain substance have been mixed in, it shows 240. How much was there?
3. What happens to the formula when $m$ is far smaller than $m_\mathrm{p}$? Compare it with a carrier.
4. For which of the two ways must you be able to weigh the active sample beforehand?
:::

::: exercise exr:inv-why-barium {level=2 kind=context}
**The company of radium.** Marie Curie reports that one active substance of the ore went with bismuth, and another one with barium. The second got the name radium [@curielecture1911].

1. Where do radium and barium stand in the Periodic Table? Use it to explain why they travel together.
2. She writes that the salts of radium are mostly *less* soluble than those of barium. So in which part does the radium gather when a part of the mixed salt crystallizes and a part stays in the water?
3. In the mixed chlorides there were at first about 3 parts of radium in 100,000. How could anybody know this before radium had been weighed?
4. Could the same repeated crystallizing part barium-140 from barium? Give your reason in one sentence.
:::

::: exercise exr:inv-a-falling-curve {level=2 kind=data views=true}
**One curve, two causes.** @fig:inv-problem-activity shows two rows of counts from one bottle. For the open rings the whole closed bottle stood before the counter. For the full discs only a drop of the water was counted, and both rows are scaled to 1,000 at the start.

1. Read the half-life of the nuclide. Which row do you use?
2. Which share of what has not decayed is still in the water after 12 h, and after 72 h?
3. Sketch the *share in the water* against time. What does the curve do after two days?
4. Somebody has only the full discs of the first 12 hours. Which "half-life" does he find? How would he notice his mistake with one more week?
:::

::: figure fig:inv-problem-activity {fig=p10-08-problem-lost-activity width=1}
For @exr:inv-a-falling-curve. Open rings: the whole bottle. Full discs: the water in it. The scale on the left has a factor of ten between its lines. Invented.
:::

::: exercise exr:inv-a-clean-water {level=2 kind=context}
**Check a sentence.** In a report stands: "After the treatment the counter showed nothing in the water. The water is clean, and the activity is gone."

1. The sentence draws two conclusions from one count. Which?
2. For each of them write down what else might be true.
3. Write three questions to the author.
4. Write the sentence again, so that it says only what was measured.
:::

## An evening's work

::: exercise exr:inv-the-best-hour {level=3 kind=computation}
**The best hour.** A mother with a half-life of 12.75 days makes a daughter with one of 1.68 days. At the time zero all of the daughter is taken away. The activity of the mother is then 1.

1. Show that the activity of the daughter is largest at $t_\mathrm{max} = \ln(\lambda_2/\lambda_1)/(\lambda_2 - \lambda_1)$, and compute it. How large is it then?
2. After how many days has the daughter 90 percent of this largest value for the first time?
3. Plan P takes the daughter away every 3 days, plan Q every 6 days, both for 12 days. Add up the activities that each plan collects.
4. Which plan is "the best"? For what?
:::

::: exercise exr:inv-smallest-crystal {level=3 kind=estimation}
**How large could the crystal be?** Suppose that *all* barium in 1 kBq of barium-140 could be made into one cube of barium sulfate. The solid has a density of 4.5 g/cm³ and a molar mass of 233 g/mol for plain barium.

1. How long is the edge of the cube? Could you see it?
2. Compare it with the grain of dust of @sec:inv-dust.
3. Do the same for 20 mg of barium.
4. The distance between two neighbours in a crystal is about 0.4 nm. How many barium ions of the cube of question 1 lie at its surface? What does this say about the way of a trace through a beaker, even if a crystal did form?
:::

::: exercise exr:inv-two-leaves {level=3 kind=context}
**What the black spot leaves open.** Two leaves of one plant lie on one plate, as in @fig:inv-black. The plant took up a compound with active phosphorus through its root. The young leaf is black, and the old one is grey.

1. A student writes: "The young leaf needs more phosphorus." List what the picture shows, and what the student has added.
2. The young leaf is thinner. The electrons of phosphorus-32 have much energy, and those of phosphorus-33 have little. For which of the two does the thickness of the leaf matter more, and in which direction does it change the picture?
3. Invent two control experiments that could prove the student wrong.
4. How would you find out in which molecule the phosphorus sits?
:::

::: exercise exr:inv-how-pure {level=3 kind=derivation}
**A weak line beside a loud companion.** A detector shall show a weak line that brings 5 counts per minute. The companion brings $R$ counts per minute in all, and the share $q$ of them falls into the window of the weak line. In each step of cleaning the share $x$ of the companion stays.

1. Show that after $n$ steps the companion brings $q R x^n$ counts per minute into the window. How many steps are needed until this is less than a limit $b$?
2. Compute $n$ for $R = 2 \times 10^{6}\ \mathrm{min^{-1}}$, $q = 0.02$, $x = 0.05$ and $b = 1\ \mathrm{min^{-1}}$.
3. Each step also takes a tenth of the wanted nuclide. How many counts per minute are left in the line?
4. With the companion at 0.25 counts per minute in the window: how long must one count until the line stands three doubts above zero? Count the doubt of line and companion together.
5. Would a fifth step pay?
:::

::: exercise exr:inv-two-laboratories {level=3 kind=data}
**Two laboratories and one bottle.** A solution of a long-lived trace is divided. Laboratory 1 keeps 100 mL in a bottle with 120 cm² of wet wall. Laboratory 2 fills 5.0 mL into a small tube with 15 cm² of wet wall. A week later both count the water. Laboratory 1 finds 769 counts per minute in each millilitre, and laboratory 2 finds 571. Each says that the other has worked badly.

1. For a trace the count on each square centimetre of wall is a fixed multiple $K$ of the count in each millilitre of water. Why is this right for a trace, and wrong for a gram?
2. Show that $c = c_0/(1 + K S/V)$, with the wall $S$ and the volume $V$.
3. Find $K$ and the true count $c_0$ from the two results.
4. Which share of the trace sits on the wall in each laboratory?
5. Each count has a doubt of 1 percent. About how large is the doubt of $c_0$?
6. What should both do the next time?
:::
