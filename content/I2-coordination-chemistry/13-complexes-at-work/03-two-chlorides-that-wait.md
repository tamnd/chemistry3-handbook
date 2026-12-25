---
title: Two Chlorides That Wait
---

Barnett Rosenberg was a physicist. Under the microscope a cell that divides looked to him like iron filings round a magnet, and so he had an idea that nobody else had: perhaps an electric field can stop cells from dividing. In 1965 he and his group let a current go through a solution with bacteria. As electrodes they took platinum, because platinum was thought to do nothing in a living thing.

The bacteria stopped dividing. They went on growing, up to 300 times their normal length. When the current was off, they divided again [@ncicisplatin2026].

::: figure fig:wrk-current {fig=i2-13-story-of-a-current width=1}
The experiment of 1965 as a drawing. A cell that cannot divide goes on growing and becomes a long thread. The length in the picture is not to scale.
:::

It looks like a proof. Current on: no division. Current off: division. What more can one want?

They were not content, and they looked for two years. Then they knew: the field did nothing. A little of the platinum that "does nothing" had gone into the solution, and one of its compounds stopped the cells. After two more years they had the compound [@ncicisplatin2026]. Chemists had known it for more than a hundred years, and Werner had given it its shape. It is $\ce{[PtCl2(NH3)2]}$ with the two chlorides side by side.

Trials with patients began in 1972, and in 1978 it was approved as a medicine in the United States. For cancer of the testicle, for which there had been little hope before, it changed a great deal [@ncicisplatin2026]. Its name is cisplatin, and we use it here as a name for the substance. It is dangerous to touch or to breathe in (@sec:wrk-hazards), and only trained people work with it. This section follows one metal ion on its way. It is no advice for anybody who is ill: that is a matter between them and their doctors.

## Four corners {#sec:wrk-four-corners}

Platinum(II) has eight d electrons, and four neighbours in a flat square. You know this from Chapter 4. Two of the neighbours are ammonia, two are chloride. The two ammonia stay on for practically the whole story. The two chlorides are the doors.

::: figure fig:wrk-two-forms {fig=i2-13-two-forms-of-platinum width=1 interactive=cis-or-trans-platinum}
The cis form and the trans form. The lengths, 204 pm to nitrogen and 232 pm to chlorine, are measured in a crystal of the trans form [@cod1538403]. The shapes are drawn as ideal squares and are not measured. Turn the square: no turn makes one form of the other.
:::

## Full of chloride, empty of chloride {#sec:wrk-chloride}

In water one of the chlorides can go, and water takes its place. This is an aquation (@def:exg-aquation):

$$\ce{[PtCl2(NH3)2] + H2O <=> [PtCl(H2O)(NH3)2]+ + Cl-}$$

The complex with a water is the one that reacts with the big molecules of the cell [@basu2010]. As long as both chlorides are on, little happens. So everything depends on where this reaction stands.

::: derivation der:wrk-share-with-chloride (The share goes with the chloride outside) {lean="none: a rearranged quotient of amounts, no theorem of its own"}
Call the constant of this reaction $K_1$. Water is the solvent and is not written.

$$K_1 = \frac{[\text{one water}]\,[\ce{Cl-}]}{[\text{two chlorides}]}$$

Divide by the chloride:

$$\frac{[\text{one water}]}{[\text{two chlorides}]} = \frac{K_1}{[\ce{Cl-}]}$$

The left side is what we want to know: how much platinum has an open door for each one that is still closed. The right side has a constant above and the chloride of the surroundings below. So if there is ten times less chloride around, the ratio becomes ten times larger. Nothing about the platinum itself has to change.
:::

Now the point of the story. In the blood plasma there is much chloride, about 103 mmol/L. In the cell there is little: down to 4 mmol/L [@basu2010]. The platinum does not have to be told where it is. The chloride tells it.

::: figure fig:wrk-outside-inside {fig=i2-13-chloride-outside-and-inside width=1}
Left the blood, with much chloride. Right the cell, with little. The platinum is the same, but its open form becomes 26 times larger beside the closed one. The dots of chloride are counted for 103 and 4 mmol/L.
:::

::: example ex:wrk-chloride-in-and-out (One constant for two places)
A paper of 2002 took the constants that others had measured, and computed which forms there are in three solutions [@yotsuyanagi2002]. For a glass like blood (pH 7.4, chloride 0.11 mol/L) it gives 85 % with two chlorides, 4 % with one water, and 11 % in which this water has lost an H⁺. For a glass like the inside of a cell (pH 7.1, chloride 0.010 mol/L) the three numbers are 44 %, 24 % and 30 %.

*Take the constant out of the first glass.*

$$K_1 = \frac{0.04 \times 0.11}{0.85} = 5.2 \times 10^{-3}$$

*Foretell the second glass.* There the chloride is 0.010 mol/L:

$$\frac{K_1}{[\ce{Cl-}]} = \frac{5.2 \times 10^{-3}}{0.010} = 0.52$$

*Compare.* The paper has 24/44 = 0.55. The two agree as well as they can, because "4 %" may be anything from 3.5 to 4.5.

*A third glass.* In a salt solution as it is used in hospitals the chloride is 0.154 mol/L. Then the ratio is 5.2 × 10⁻³/0.154 = 0.034. The paper says "about 3 %".

*Sum up.* With one chloride gone, with or without the H⁺, there are 4 + 11 = 15 % in the blood glass and 24 + 30 = 54 % in the cell glass.

*What this shows and what it does not.* We found a constant again that the authors had put in. It shows that we read the table right and that one constant is enough for three glasses. It does not show that a real cell does the same. A cell is not a glass, and it does not wait until nothing changes.
:::

::: figure fig:wrk-shares {fig=i2-13-shares-of-platinum width=1 interactive=how-much-is-open}
How the three forms share the platinum when the chloride goes from much to little, computed with $K_1 = 5.3 \times 10^{-3}$ and a p*K*a of 7.0 for the water on the platinum, at pH 7.4. The marks are chloride of 103 and 4 mmol/L. In the moving figure you choose the chloride and the pH.
:::

## The clock {#sec:wrk-platinum-clock}

A share at the end is one thing. How long does it take?

The rate constant for the loss of the first chloride is 1.62 × 10⁻⁵ s⁻¹ at 25 °C [@spiegel2026]. In each second sixteen of a million are opened. The half-life is

$$\frac{0.693}{1.62 \times 10^{-5}\ \text{s}^{-1}} = 4.28 \times 10^{4}\ \text{s} = 11.9\ \text{hours}$$

(In the body it is warmer, and it goes faster. Other groups found between 1.68 and 2.06 × 10⁻⁵ s⁻¹ [@spiegel2026].)

::: figure fig:wrk-clock {fig=i2-13-clock-of-platinum width=1}
The line of times from Chapter 12, with platinum on it. Nickel would lose such a ligand before you could look. For the last member of the row it is half a day.
:::

Think of the three metals of one column: nickel, palladium, platinum. In Chapter 12 a cyanide was exchanged on them with speeds of 200,000 to 7 to 1 (@sec:exg-mark). A nickel complex with this shape would have lost everything in the vein, in the first moment. Palladium would be far too fast as well. Platinum is patient enough to travel and not so patient that it never arrives.

So this is a job for *time*. The constant $K_1$ says that a good part of the platinum should be open, even in blood. Because the step takes hours, most of it is still closed when it gets where it is going.

## Side by side {#sec:wrk-side-by-side}

And what does the open platinum do in the cell? It looks for nitrogen. DNA has nitrogen atoms at the edge of its steps, and the best one sits in the base guanine, at the place called N7 [@basu2010]. When one door is open, platinum takes hold of one guanine. Then the second chloride goes, and the platinum takes the next guanine, on the same strand.

Can it reach? Do the geometry. The two free places of the cis form stand at a right angle, each about 204 pm away from the platinum. Their distance is

$$204\ \text{pm} \times \sqrt{2} = 289\ \text{pm}$$

In the trans form they are on opposite sides, and their distance is 2 × 204 = 409 pm.

In 1995 the crystal of a short piece of DNA with cisplatin on it was measured [@takahara1995]. We took the places of the atoms out of the data bank and computed the distance between the two N7: 289 pm in one of the two molecules of the crystal, 292 pm in the other. The right angle of the platinum fits as if made for it.

::: figure fig:wrk-bend {fig=i2-13-platinum-bends-dna width=1}
Two neighbouring guanines on one strand, held together by platinum, from the measured crystal [@takahara1995]. In undisturbed DNA the flat bases lie nearly parallel, like steps of a stair. Here they lean apart by about 30°.
:::

The two steps are pulled together at one side, and the stair gets a kink. The machines that read and copy DNA stumble over it. A cell that cannot repair it dies, or stops dividing, which is what the long bacteria had shown.

::: figure fig:wrk-reach {fig=i2-13-trans-reaches-other-places width=1}
The same square, twice. The two free places of the cis form are 289 pm apart. Those of the trans form are 409 pm apart, with the platinum between them.
:::

The trans form cannot do this. It hardly forms bridges between neighbours on one strand. It does bind to DNA, but to one place only, or to places on both strands [@kishimoto2019], and as a medicine it does not work. The atoms are the same, the metal is the same, the bonds are the same. In Chapter 3 you counted isomers on paper. Here the difference between 90° and 180° decides whether a substance is a medicine.

## What goes wrong {#sec:wrk-platinum-wrong}

Platinum(II) is a soft metal. Nitrogen is good for it, and sulfur is better. Cells are full of molecules with sulfur, such as glutathione, and these catch a part of the platinum before it gets to the DNA [@basu2010]. By the rule of Chapter 9 you could have foretold it.

And platinum does not ask what kind of cell it is in. Healthy cells are hit as well, above all in the kidneys, and some tumours learn to live with it [@basu2010]. That is the reason why such a medicine is given only by specialists who watch the patient, and why chemists have since made relatives of it with other doors.

::: misconception mis:wrk-works-because-strong (A medicine works because it holds strongly)
"Cisplatin is a good medicine because platinum forms such strong bonds."

@sec:wrk-platinum-clock and @fig:wrk-reach speak against it. It is true that the last bonds, to nitrogen, have to last. But the trans form makes the same bonds and does not do the job. A platinum with four ligands that never let go would do nothing at all. The job needs two ligands that let go at the right time, two that do not, and a right angle between them.
:::

## The passport of the platinum {#sec:wrk-passport-platinum}

| Question | Answer |
| --- | --- |
| Metal | platinum(II), eight d electrons |
| Neighbours | two nitrogen at 204 pm, two chlorine at 232 pm, a flat square, the like ones side by side |
| Gap | large; it makes the square, and it makes the metal slow |
| Spin | none single |
| Strength and time | $K_1 = 5 \times 10^{-3}$; half-life of the first chloride 11.9 hours at 25 °C |
| **The job hangs on** | **the time, and the right angle** |
| What goes wrong | sulfur catches it, and healthy cells are hit too |

::: check chk:wrk-platinum
A made-up complex Q has the same square, with two ligands X in place of the two chlorides. Its $K_1$ is the same. Its first X leaves with a half-life of 2 seconds.

1. How large is the share of open Q in blood when nothing changes any more: smaller, the same or larger than for cisplatin?
2. What happens on the way to the cell that does not happen with cisplatin?
3. A second complex, R, has X ligands with a half-life of 300 years. What is wrong with this one?
4. Which of the four questions tells cisplatin from Q and R, and which tells it from its trans form?
:::

**Look back.** The chloride of the surroundings says where the reaction stands, and the clock says when. The metal of the next section must do neither: it must not let go at all.
