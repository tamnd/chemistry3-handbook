---
title: Powers and decades
---

A glass holds sugar water with \qty{1}{mol/L}. That is 342 g of sugar in a litre, as sweet as a syrup. Take one tenth of the water out into a new glass, and fill the new glass up with clean water to the old volume. Now do the same with the new glass, and then again with the next one. How often can you do this before the sugar is gone?

Let us look at one drop from each glass. A drop has a volume of about 50 µL, which is \qty{5.0e-5}{L}, or 0.000050 L. In a drop from the first glass there is

$$ \qty{1}{mol/L} \times \qty{5.0e-5}{L} = \qty{5.0e-5}{mol} $$

of sugar. One mole has $\const[4]{N_A}$ times one molecule, so the drop has

$$ \qty{5.0e-5}{mol} \times \const[4]{N_A} = \qty{3.0e19}{} $$

molecules. Written out, that is 30,000,000,000,000,000,000.

You do not have to divide this number by ten again and again. Look at the zeros. There are 19 of them behind the 3. Each new glass has one tenth of the sugar of the glass before, and one tenth of a number with zeros at its end has one zero less. So after 19 steps no zero is left, and a drop has 3 molecules of sugar. @fig:lgs-dilution-row shows both ends of the row.

::: figure fig:lgs-dilution-row {fig=f1-02-dilution-row width=1}
Each glass is a tenth as strong as the one before. The numbers below are the sugar molecules in one drop of 50 µL. After 20 steps most drops have none.
:::

And one step further? The sum says 0.3 molecules. There is no such thing as a third of a sugar molecule. The number 0.3 is a mean: of ten drops, about three have a molecule, and the others are clean water.

Twenty steps, then, and a drop goes from a syrup to nothing. The number 30,000,000,000,000,000,000 sounds like no end at all, but you counted down from it on your fingers and toes. That worked because you did not count molecules. You counted *steps of ten*.

## Counting zeros {#sec:lgs-zeros}

The number 1000 is three tens multiplied, $10 \times 10 \times 10$. We write it $10^3$ and say "ten to the third". The small 3 is called the [exponent]{.idx}. It says how many tens are multiplied. For ten it also says how many zeros the number has.

Multiply 100 by 1000. You get 100,000. Two zeros and three zeros make five zeros. In the new way of writing this is

$$ 10^2 \times 10^3 = 10^{2+3} = 10^5. $$ {#eq:lgs-add}

Read the line twice. On the left two numbers are *multiplied*. In the exponent, two numbers are *added*. Everything in this chapter comes from this one line.

Division takes zeros away. $100{,}000/100 = 1000$, or $10^5/10^2 = 10^{5-2} = 10^3$. What happens when no zero is left? A hundred divided by a hundred is 1. The exponents say $10^{2-2} = 10^0$. So $10^0$ is 1. It must be, or the rule would stop here.

Go on in the same way. A hundred divided by a thousand is 0.1, and the exponents say $10^{2-3} = 10^{-1}$. So $10^{-1}$ is 0.1. The minus does not make the number negative. It says that you *divide* by ten and do not multiply.

| Steps from 1 | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Written as a power | $10^{-3}$ | $10^{-2}$ | $10^{-1}$ | $10^0$ | $10^1$ | $10^2$ | $10^3$ |
| The number | 0.001 | 0.01 | 0.1 | 1 | 10 | 100 | 1000 |

One place to the right is always "times ten", and one place to the left is always "divided by ten". Such a step has a name, a [decade]{.idx}. In a calendar a decade is ten years more. Here it is ten times as much. @fig:lgs-decades shows three of them.

::: figure fig:lgs-decades {fig=f1-02-decades width=1}
Three steps, from one dot to a thousand. Each step has ten times as many dots as the one before. The next step would need ten pictures like the last one.
:::

The dots tell you why people misjudge such numbers. The step from 100 to 1000 has the same name as the step from 1 to 10, and it brings a hundred times as many new dots.

## The second ruler {#sec:lgs-second-ruler}

Now give each decade the same space on the paper. This makes the ruler on which chemists put concentrations. @fig:lgs-concentration-scale goes from pure water to a litre with one molecule in it.

::: figure fig:lgs-concentration-scale {fig=f1-02-concentration-scale width=1}
All concentrations in water fit between two ends. At the right end is water itself. At the left end one molecule is left in a whole litre. Each mark is a factor of ten.
:::

You can compute both ends. A litre of water at 25 °C has a mass of 997 g, and one mole of water has 18.0 g. So the water in water is $997/18.0 = 55$ mol/L, and nothing dissolved in it can be much denser than that. On the left, one molecule is $1/(\const[4]{N_A}) = \qty{1.7e-24}{mol}$. If it is by itself in a drop of \qty{5.0e-5}{L}, the concentration is \qty{3.3e-20}{mol/L}. You have been there already, on the way from glass 19 to glass 20.

Between the drop and pure water lie 21 decades. A step of pH is one of them. @fig:lgs-two-rulers puts seven solutions on both kinds of ruler, so that you can see what each one is good for.

::: figure fig:lgs-two-rulers {fig=f1-02-two-rulers width=1 interactive=two-rulers}
The same seven solutions on two rulers. (a) Equal distances are equal *amounts* of $\ce{H+}$. Four of the seven marks lie on the zero, as far as the eye can tell. (b) Equal distances are equal *factors*, and each mark has its own place.
:::

The first ruler answers the question "how much more?". If the question is how much base uses up all the acid, that is the one you need. The second ruler answers "how many times?".

One thing is missing on the second ruler: a zero. Go to the left as far as you like. Each step divides by ten, and a tenth of something is still something. On paper you can thin the sugar water for ever. In the glass it ends at one molecule. The ruler knows nothing about molecules.

::: example ex:lgs-ruler (The ruler to the Moon)
How far away is the mark of pH 1, when pH 14 is at 1 mm? The ruler counts ions, so the distances have the same quotient as the concentrations:
$$ \frac{10^{-1}\ \mathrm{mol/L}}{10^{-14}\ \mathrm{mol/L}} = 10^{-1-(-14)} = 10^{13}. $$
Subtracting a negative exponent adds it. So the mark is at $10^{13}$ mm. A metre is $10^3$ mm, and a kilometre is $10^3$ m, so a kilometre is $10^6$ mm. That leaves
$$ \frac{10^{13}\ \mathrm{mm}}{10^{6}\ \mathrm{mm/km}} = 10^{7}\ \mathrm{km}. $$
Compare it with the way to the Moon: $10^7/385{,}000 = 26$.
:::

## Between the marks {#sec:lgs-between}

A solution has \qty{3}{mol/L} of salt. Where does it go on the second ruler? Somewhere between 1 and 10. You might put 5 in the middle of this step, because 5 is half of 10. Test it. The middle is the place that you reach with *half* a step. Two half steps make a full step, so two equal factors must give 10. Is it 5? No, $5 \times 5 = 25$. Is it 3? Nearly, $3 \times 3 = 9$. Try 3.2, and you get 10.24. The number is 3.16, the square root of 10:

$$ \qty{3.16}{} \times \qty{3.16}{} = \qty{9.99}{}, \qquad\text{so}\qquad 10^{\qty{0.5}{}} = \sqrt{10} = \qty{3.16}{}. $$

An exponent does not have to be a whole number. It says how far you go, and you can go half a step.

Where is 2? Double again and again, and count: 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024. After ten doublings you are at 1024, a little more than 1000. A thousand is three steps from 1. So ten doublings are about three steps, and one doubling is about 0.30 of a step.

From this one number you get most of the others.

- Two doublings make 4, so 4 is at 0.60. Three make 8, so 8 is at 0.90.
- Half of 10 is 5. Go one full step up and one doubling back: $1 - 0.30 = 0.70$.
- Three times three is 9, which is a little less than 10. So 3 stands a little before the middle, at 0.48.
- Two times three is 6, so 6 is at $0.30 + 0.48 = 0.78$.

| Number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Place in the step | 0 | 0.30 | 0.48 | 0.60 | 0.70 | 0.78 | 0.85 | 0.90 | 0.95 | 1 |

Learn the 0.30 by heart and forget the rest, because you can find it again. @fig:lgs-between-the-marks has the whole step. The marks crowd together toward the right end. The way from 1 to 2 is a doubling, and the way from 9 to 10 is a gain of only one ninth.

::: figure fig:lgs-between-the-marks {fig=f1-02-between-the-marks width=1}
One step of the ruler, enlarged. The jumps above are doublings, and all three have the same length. The half-way place belongs to 3.16.
:::

The next step, from 10 to 100, has the same pattern with 20, 30, 40, and so has each other step. So any number has its place. Split it into a power of ten and a number between 1 and 10. The power tells you *which step*, and the number tells you *where in it*.

::: example ex:lgs-place (The place of a concentration)
A vinegar has about \qty{0.0038}{mol/L} of $\ce{H+}$. Written as a power it is $3.8\times10^{-3}$. The power brings you to the mark $-3$. From there 3.8 lies a little before 4, so at about 0.58. The place is $-3 + 0.58 = -2.42$.

Go to the right from $-3$, also when the number is small. Then you never have to ask which side you are on.
:::

## A quotient has a length {#sec:lgs-quotient}

Take a strip of paper, and mark on it the way from 1 to 2 in @fig:lgs-between-the-marks. Lay the strip from 2 to 4. It fits. It fits from 5 to 10 as well, and on the next step from 30 to 60. On this ruler a length is a factor, and the same factor has the same length at every place.

This is also where the new ruler plays tricks on the eye. In @fig:lgs-reading the arrows B and C are the same distance apart as C and D. What does that say about the numbers?

::: figure fig:lgs-reading {fig=f1-02-reading width=1}
A ruler as it stands on the axis of a graph, with only the powers of ten named. The short marks between them are 2, 3, 4 and so on to 9.
:::

Read them first. Arrow A points at the third short mark after 1. The first is 2, the second is 3, so A is 4. Arrow B is on the mark 10. Arrow C is one short mark behind the 100, on 200, and D is at 4000. From B to C the number grows by 190, and from C to D by 3800. The two *differences* have nothing in common, but the two *quotients* are the same: $200/10 = 20$ and $4000/200 = 20$.

::: pitfall pit:lgs-middle (What is in the middle of 1 and 100?)
On an ordinary ruler it is 50.5. On this ruler it is 10, because 10 is ten times 1, and 100 is ten times 10. When you read a graph with such an axis, look first at the numbers beside it. If they go 1, 10, 100, a point half-way between two of them is *not* half-way in the glass.
:::

::: check chk:powers-and-decades
1. Write as one power of ten: $10^4 \times 10^{-6}$, and $10^{-3}/10^{-5}$.
2. A solution with \qty{1}{mol/L} is thinned to one tenth, eight times in a row. What is its concentration? How many molecules are in a drop of 50 µL?
3. Where in the step is 2.5? Use only that 2 is at 0.30.
4. On a ruler with powers of ten, the marks 1 and 10 are 6.0 cm apart. How far is 20 from 1?
5. A friend looks at @fig:lgs-reading and says that arrow A points at about 6, because it stands a little past the middle between 1 and 10. What do you say?
:::

You can now find the place of a number on the ruler: 2 is at 0.30, and 0.0038 is at −2.42. So each number has a second number that belongs to it. What does this second number tell you, and what can you compute with it?
