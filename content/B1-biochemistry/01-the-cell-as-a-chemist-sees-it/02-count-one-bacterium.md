---
title: Count one bacterium
---

How do you count something that you cannot see? Volume P1 did it with a balance (@sec:the-mole). You take the mass of all, divide by the mass of one, and the count is there. Now we do it for a whole cell.

## One picogram {#sec:cel-one-picogram}

We need one cell to count, and real cells differ. A cell of the gut bacterium *Escherichia coli* that grows fast is several times as heavy as one that grows slowly. So this book takes *one* rounded cell and keeps it for all chapters.

::: model mod:cel-bacterium (The model bacterium) {lean="none: a set of rounded values"}
A rod, 1 µm wide and 2 µm long, with a volume of 1 fL and a mass of 1 pg. Of this mass 70 percent is water. The dry rest is 55 percent protein, 20 percent RNA, 10 percent lipid, 3 percent DNA and 12 percent other things [@bionumberscomposition2026; @bionumbersecoli2026]. The room inside the membrane is 0.9 fL. A mean protein has 300 amino acids and 33,000 g/mol.
:::

Is that consistent? A rod of 1 µm by 2 µm with round ends has 1.3 fL and not 1, and with the density of water it weighs more than 1 pg. The numbers are rounded, and each of them can be wrong by a quarter or so. We come back to this at the end of the section.

Now cut the picogram into its parts. The water is 0.70 pg. The dry mass is 0.30 pg, and 55 percent of it, 0.165 pg, is protein (@fig:cel-mass).

::: figure fig:cel-mass {fig=b1-01-where-the-mass-is width=1}
Where the mass of one picogram is. The upper bar is the whole cell. The lower bar shows its dry part, three times as long as it is above. The numbers are femtograms, thousandths of a picogram.
:::

## From mass to number {#sec:cel-mass-to-number}

::: example ex:cel-water-count (How many molecules of water?)
The cell has 0.70 pg of water. How many molecules is this?

*Solution.* A picogram is $10^{-12}$ g. One mole of water has 18.0 g.
$$ N = \frac{\qty{0.70}{} \times 10^{-12}\ \text{g}}{\qty{18.0}{}\ \text{g/mol}} \times \const{N_A} = \qty{2.3}{} \times 10^{10}. $$

*Check.* Water has 55 mol/L, and 0.70 fL of it is $0.70 \times 10^{-15}$ L. The product with $N_\mathrm{A}$ is $2.3 \times 10^{10}$ again. This is about three molecules of water for each person on Earth, in a thing that no eye can see.
:::

::: example ex:cel-protein-count (How many proteins?)
The cell has 0.165 pg of protein, and one mole of a mean protein has 33,000 g. How many proteins are there, and how many molecules of water for each?

*Solution.*
$$ N = \frac{\qty{0.165}{} \times 10^{-12}\ \text{g}}{33000\ \text{g/mol}} \times \const{N_A} = \qty{3.0}{} \times 10^{6}. $$
Three million proteins. For each of them there are $2.34 \times 10^{10}/(3.01 \times 10^{6}) = 7800$ molecules of water.

*Check.* A second way starts from one measured number. A litre of a bacterium has 0.19 to 0.24 kg of protein. With 1 fL this gives between 2 and 4 million molecules, says the book that collected such measurements [@bionumbersproteins2026]. Our 3 million are in the middle.
:::

Stop for a moment at these two results. The water weighs only four times as much as the protein. Yet there are 7800 molecules of it for each protein. Mass and number are two different views of one cell, and a protein is 1800 times as heavy as a molecule of water (@fig:cel-water-each).

::: figure fig:cel-water-each {fig=b1-01-water-for-each-protein width=1}
One mean protein and its share of the water. All 7800 molecules together make a ball that is 8 nm wide, with the protein in the middle. They are drawn to scale, and the figure shows one flat slice of the ball.
:::

The same division works for everything else in the cell. @fig:cel-ladder has the result.

::: figure fig:cel-ladder {fig=b1-01-count-ladder width=1}
Who is there, and how often? Each step on the scale is a factor of ten. Computed from the masses and concentrations of the model bacterium.
:::

| What | How we know it | Number in the cell |
| ------------------ | ------------------------------------------ | --------------- |
| water | 0.70 pg | 23 billion |
| ions $\ce{K+}$ | about 200 mmol/L [@bionumbersmetabolites2026] | 110 million |
| glutamate, a free amino acid | about 100 mmol/L [@bionumbersmetabolites2026] | 54 million |
| lipids | 0.030 pg, about 750 g/mol | 24 million |
| proteins | 0.165 pg, 33,000 g/mol | 3.0 million |
| ribosomes | 85 percent of the 0.060 pg of RNA | 17,000 |
| DNA, the long double chain | 0.009 pg, 2.9 billion g/mol | about 2 |

A *ribosome* is the machine that builds proteins. It is made of about fifty proteins and three chains of RNA [@wikipediaribosome2026]. It weighs 2.7 million g/mol [@bionumbersribosomes2026], and two thirds of that is RNA. The last line of the table is special. Everything else in the cell is there in thousands or millions. The plan is there once, or a few times in a cell that gets ready to divide. Its double chain has 4.6 million pairs of nucleotides [@wikipediaecoli2026].

::: example ex:cel-glutamate (From concentration to number)
Glutamate has a concentration of about 100 mmol/L inside the cell. How many molecules is this, and how many for each protein?

*Solution.* The room inside is $0.9 \times 10^{-15}$ L. So
$$ N = c\,V N_\mathrm{A} = \qty{0.100}{} \times \qty{0.9}{} \times 10^{-15} \times \qty{6.02}{} \times 10^{23} = \qty{5.4}{} \times 10^{7}. $$
These are 54 million molecules, 18 for each protein.

*Check.* All 54 million together weigh $0.100 \times 0.9 \times 10^{-15} \times 146 = 1.3 \times 10^{-14}$ g. This is 13 fg, or 4 percent of the dry mass. It fits into the 12 percent of other things.
:::

## How sure are we? {#sec:cel-how-sure}

A number without its doubt is half a number. What can go wrong with the 3 million? We used four inputs: the mass of the cell, the share of water, the share of protein in the dry mass, and the mass of one protein. Ask of each one by how much it could be off.

- *The mass of the cell.* This is the large one. The dry mass of the same bacterium goes from 0.15 pg to 0.87 pg, with the food that it gets [@bionumbersecoli2026]. For one cell that somebody hands you, the count can be half or three times as large.
- *The shares.* For a cell of known size the authors of the table expect 10 to 30 percent [@bionumberscomposition2026].
- *The mean protein.* The 300 amino acids are a rounded mean over all copies, right within 10 to 20 percent [@bionumbersproteins2026].

So we write: *about 3 million, right within a factor of two for a cell of this size* (@fig:cel-doubt). This is not a weak result. Before you did the division you could not say if a bacterium has a thousand proteins or a billion. Now both are ruled out.

::: figure fig:cel-doubt {fig=b1-01-count-with-doubt width=1}
The same count four times. The dot is our result, and the bar is the range that this one input leaves open. The lowest row has the two ends of the estimate in the book [@bionumbersproteins2026].
:::

A good habit goes with it. When you print a number with a doubt of a factor of two, print one digit, or two at the most. "3,011,070 proteins" is what the calculator says, and six of its digits mean nothing.

Is there a way to test the count? You can count the proteins of a cell with a different method. One cuts all of them into pieces and weighs and counts the pieces in a mass spectrometer. For bacteria the sums agree with the estimate. For larger cells some of the sums came out up to ten times lower, and the authors of the collection do not yet know which side is wrong [@bionumbersproteins2026]. @exr:cel-two-books looks at such a case.

::: check chk:count-one-bacterium
1. Four numbers for the model bacterium stand on the cards of @fig:cel-check-number. One is wrong by a factor of about a thousand. Which one? Find it without a calculator, from the other three.
2. The cell takes up water and swells to 1.2 pg. The proteins stay. How many molecules of water are there now for each protein?
3. A protein of 66,000 g/mol makes one percent of the mass of all proteins. How many copies are there?
4. Which of these is the best sentence? "The cell has 3,011,070 proteins." "The cell has about 3 million proteins, give or take a factor of two." "Nobody can know how many proteins a cell has."
:::

::: figure fig:cel-check-number {fig=b1-01-check-which-number width=1}
For check question 1. Four cards, one wrong number.
:::
