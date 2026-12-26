---
title: How Forbidden Is It?
---

**Not yet tested by a person.** The numbers of this lab come from two public lists. A program did the sums, and no reader has done the lab for us yet.

## The question

The spring says: one step, and no other. Two real bonds do not read our books. How large is the price that they pay for two steps, for three and for four? And is the price the same for both?

::: lab lab:jmp-how-forbidden (The price of a step) {kind=data data=overtones materials="none"}

You need squared paper, or a program that draws points, and a calculator with the key log. The work takes about 40 minutes. The table has the areas of the bands of carbon monoxide and hydrogen chloride, for one molecule in its lowest state. We added up the lines of the lists of ExoMol [@exomolco; @exomolhcl]. The file is `data/P5/overtones`.

| Steps | CO: place, cm⁻¹ | CO: area, cm | HCl: place, cm⁻¹ | HCl: area, cm |
| ------ | ------------ | ------------ | ------------ | ------------ |
| 1 | 2143 | 1.03 × 10⁻¹⁷ | 2886 | 6.27 × 10⁻¹⁸ |
| 2 | 4260 | 7.66 × 10⁻²⁰ | 5668 | 1.53 × 10⁻¹⁹ |
| 3 | 6350 | 4.60 × 10⁻²² | 8347 | 1.15 × 10⁻²¹ |

1. **Guess.** By how much does the area fall from one step to two? Write down a number for each molecule before you compute.
2. **The price.** Divide each area by the next one. You get two numbers for each molecule.
3. **The logarithm.** Take the logarithm (base ten) of the six areas.
4. **Draw.** Put the number of steps on the horizontal axis and the logarithm on the vertical one. Use two kinds of points. Leave room for a fourth step.
5. **Continue.** Draw a line through the last two points of each molecule and read off the area for four steps. This is your forecast.
6. **The other fall.** Compute the transition dipole of each band with @eq:jmp-area. By how much does the *dipole* fall, from step to step?

:::

## Compare

Do your own work first. @fig:jmp-data-steps shows our drawing.

::: figure fig:jmp-data-steps {fig=p5-02-data-steps-of-co width=1}
The areas of the bands against the number of steps, on a scale of powers of ten. The fourth points were not in the table. Areas from the lists of ExoMol.
:::

| From | CO: area falls by | HCl: area falls by | CO: dipole, D | HCl: dipole, D |
| ------------ | ------------ | ------------ | ------------ | ------------ |
| one step | | | 0.108 | 0.072 |
| one to two | 135 | 41 | 0.0066 | 0.0081 |
| two to three | 167 | 133 | 0.00042 | 0.00058 |

The logarithms are −16.99, −19.12 and −21.34 for carbon monoxide, and −17.20, −18.82 and −20.94 for hydrogen chloride.

*Four steps.* A straight line through the last two points gives 2.8 × 10⁻²⁴ cm for carbon monoxide and 8.7 × 10⁻²⁴ cm for hydrogen chloride. The lists have 1.64 × 10⁻²⁴ and 4.43 × 10⁻²⁴. So the forecast is too high by a factor of about two in both cases. The price rises a little with each step.

**What the numbers say.** For a perfect spring with a straight dipole the second, third and fourth points would not be on your paper at all. In the real bonds a step more costs a factor between 40 and 300. This is steep, and it is regular. A forbidden band is not an accident. It says how far the bond is from a perfect spring, and how far its dipole is from a straight line.

**What the numbers do not say.** They do not say which of the two is guilty. The spring and the dipole can both open the door, and in the area they come together. Chapter 4 has the tools for the spring. The numbers also do not tell you what is measured and what is computed. The authors of the lists fitted a curve to measured lines, and took from this curve the lines that nobody has measured.

**If your numbers differ.** If the points of the drawing do not lie on a gentle bend, look at the exponents. An exponent that is wrong by one moves a point by one whole unit. If your dipoles are far too large, you have forgotten the root.

**Change one thing.** You have a tube in which one step of carbon monoxide takes a tenth of the light in the middle of its lines. How long must a tube with the same gas be, so that two steps do the same? (@exr:jmp-line-with-a-long-way)
