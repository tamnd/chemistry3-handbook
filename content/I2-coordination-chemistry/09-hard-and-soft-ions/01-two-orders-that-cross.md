---
title: Two Orders That Cross
---

We begin with the most boring thing in the chapter, a table. It has two lines that matter, and everything else in the chapter grows out of them.

## One step and one number {#sec:hsb-one-step}

A metal ion swims in water. One halide ion comes and takes the place of a water molecule next to the metal:

<!-- chb:allow Q003 M stands for any metal ion, and its charge is left out, as the text says -->
$$\ce{M(aq) + X^-(aq) <=> MX(aq)}$$

The charges of M and MX are left out here. The constant of this first step is $K_1$. It is worth a moment to see what it asks. It does not ask "how strong is the bond between M and X?" The water was there before. So it asks: *how much better than water is this halide, for this metal?*

Here are the logarithms, at 25 °C [@phreeqcminteq2024].

| Metal ion | fluoride | chloride | bromide | iodide |
| --- | --- | --- | --- | --- |
| iron(III) | 6.04 | 1.48 | not in the table | not in the table |
| chromium(III) | 5.20 | 0.11 | −2.02 | −4.74 |
| mercury(II) | 1.57 | 7.30 | 9.61 | 13.41 |

::: figure fig:hsb-cross {fig=i2-09-two-orders-cross width=1}
The first constant with four halides. The line of iron(III) and of its relative chromium(III) falls. The line of mercury(II) rises. One step on the scale is a factor of ten. A hollow mark was measured far from the conditions of the table, or comes from an older source.
:::

Take your prediction. Many people write the same order twice, because they think that a good ligand is a good ligand. There is no such thing. The halide that is best for iron is worst for mercury, and the two lines cross between fluoride and chloride.

Why are two numbers missing for iron? For bromide this table has none. For iodide there is a chemical reason: iron(III) takes an electron from iodide, and then neither of the two is there any more. So chromium(III), which has the same charge and does no such thing here, shows how such a line goes on.

::: example ex:hsb-iron-and-mercury (What the numbers say about a glass of water)
*The question.* How much free fluoride must be in the water so that half of the iron(III) holds one? And how much free iodide for half of the mercury(II)?

*Half and half.* Then $[\ce{MX}] = [\ce{M}]$, and from the constant $[\ce{X}] = 1/K_1$. So you read the answer from the logarithm.

*Iron and fluoride.* $10^{-6.04} = 9 \times 10^{-7}$ mol/L. That is about one millionth of a mole in a litre.

*Mercury and iodide.* $10^{-13.41} = 4 \times 10^{-14}$ mol/L.

*Turn the two round.* For iron and chloride it takes $10^{-1.48} = 0.033$ mol/L, and for mercury and fluoride $10^{-1.57} = 0.027$ mol/L. These two are nearly equal. A metal ion that holds one partner a million times better than another metal can be the weaker one with the next partner.

*What we left out.* Later steps, with a second and a third halide, and hydroxide from the water. For a real glass one needs them. For the comparison of two partners the first step is enough.
:::

## Where the numbers come from {#sec:hsb-where-numbers}

Nobody measured these numbers in the way in which they stand here. You should know what was done with them, because it matters at the end of the chapter.

They stand in a data file of a program of the U.S. Geological Survey. The file was made for a program of the Environmental Protection Agency, and the manual of that program tells where the numbers were found [@epaminteqa2supplement1999]. Most come from a collection of the American office of standards, NIST, in which three chemists had judged the work of others. A smaller part comes from a second collection, or from older versions of the same file. Behind the collections stand hundreds of papers, and nobody has opened them for this book.

::: figure fig:hsb-road {fig=i2-09-road-of-a-number width=1}
The road of one number, from a bottle to this page. At the fourth station it was changed: the makers of the file computed what the constant would be without other ions in the water. The two numbers under the picture are for aluminium(III) with fluoride.
:::

For three metals we did a sum ourselves. The file starts from mercury(II), chromium(III) and tin(II) that already hold hydroxide from the water, and we want to start from the ion with water only. So for these three each number of ours is a difference of two lines of the file.

One thing was changed on the way. An ion in water is surrounded by all the other ions, and they weaken the pull between M and X. The more salt is in the water, the more. (The amount of salt is counted as the *ionic strength*, @def:act-ionic-strength.) So a constant belongs to one ionic strength, as it belongs to one temperature. The makers of the file moved each number to an ionic strength of 0, that is, to water without any other ions, with a formula.

Many printed tables use 0.1 mol/L instead, because one can measure there. The two kinds do not agree, and must not:

- aluminium(III) with fluoride: 7.00 at 0, and by the same formula about 6.4 at 0.1;
- mercury(II) with iodide: 13.41 at 0, and about 13.0 at 0.1.

So there is a plain rule for work with constants. **Compare only numbers that belong to the same ionic strength, and write the strength beside the table.** All constants of this chapter are for an ionic strength of 0, if nothing else is said.

The manual says as well that the formula becomes less and less reliable above 0.5 mol/L. Some of our numbers were measured there. We draw them hollow. The largest jump of this kind is zinc with iodide, which was measured at 3 mol/L.

## Many metals, one measure {#sec:hsb-one-measure}

Two metals make no pattern. The file has twelve ions with both fluoride and chloride. Step through ten of them.

::: figure fig:hsb-ten {fig=i2-09-ten-metals-four-halides width=1 interactive=ten-metals}
Ten metal ions with the halides that the table has. In the book all ten lines stand together in grey, and three are drawn strongly. On the screen you go from one metal to the next. The hollow marks are the uncertain ones.
:::

Do not look at how high a line lies. Look at which way it goes. To compare the metals with one number we take one step, from fluoride to chloride:

$$s = \log K_1(\ce{Cl}) - \log K_1(\ce{F})$$

If $s$ is negative, the metal holds fluoride better. If it is positive, chloride. For iron(III) it is $1.48 - 6.04 = -4.56$, and for mercury(II) $7.30 - 1.57 = +5.73$.

::: figure fig:hsb-slope {fig=i2-09-slope-sorts-the-metals width=1}
Twelve metal ions on one line, sorted by the step from fluoride to chloride. Left of zero a metal holds fluoride better, right of zero chloride. No gap in the row says "here one class ends".
:::

There they stand. At the left end are ions with charge 3+. At the right end are silver and mercury, and near them cadmium. In between five ions with charge 2+ stand close together, from copper to zinc. All five hold fluoride a little better, by a factor of 8 to 40.

Look for a border in this row. The two widest holes lie between cadmium and silver and between silver and mercury, and there no book draws a border, because all three are called soft. When a book does draw a line, somebody has decided where. That is allowed. It is useful to remember that a person did it.

## Lead cannot make up its mind {#sec:hsb-lead}

::: figure fig:hsb-lead {fig=i2-09-lead-does-not-choose width=1}
Lead(II) in three tables, all for an ionic strength of 0. In one of them fluoride stands above chloride, in the two others below. The grey line is mercury(II) from the first table, on the same scale.
:::

Lead(II) has 1.85, 1.55, 1.70 and 2.00 for the four halides. If you try to read an order out of this line, stop. The largest and the smallest differ by less than half a power of ten.

::: example ex:hsb-lead-in-the-middle (How far may one trust a tenth?)
*The question.* For lead the step from fluoride to chloride is $1.55 - 1.85 = -0.30$. So lead holds fluoride better. Is this so?

*A second look.* There are two more files with constants for the same program. They were put together by other people from other papers [@usgswateq4f2026; @phreeqcllnl2026].

| Step from fluoride to chloride | first table | second table | third table |
| --- | --- | --- | --- |
| lead(II) | −0.30 | +0.35 | +0.61 |
| iron(III) | −4.56 | −4.72 | −4.95 |
| zinc(II) | −0.90 | −0.72 | −0.95 |
| cadmium(II) | +0.78 | +0.88 | no fluoride |
| silver(I) | +2.91 | +2.91 | +3.46 |

*What does it say?* For iron, zinc and silver the three agree about the sign, and nearly about the size. So do the two that have cadmium. For lead they do not agree about the sign. A step of 0.3 is smaller than the difference between two good tables. So the honest sentence is: *lead shows no order that we can see.*

*One more thing.* Two of the tables can have a number from the same paper. That they agree is less than two votes.
:::

::: example ex:hsb-a-false-bend (A bend that is not there)
*The question.* Cadmium(II) has 1.20, 1.98, 2.15 and 2.28 from fluoride to iodide. It goes up all the way. A student has lost the value for chloride and takes it from another table: 2.71. Now his line has a hump at chloride, and he looks for a reason why chloride is special.

*Look at the other table before you look for a reason.* In that table cadmium has 2.71 for chloride, 2.14 for bromide and 2.07 for iodide. So *its* line falls. The first table says "chloride, bromide, iodide: a little up". The other one says "a little down". Both are made by careful people.

*Answer.* The hump came from the scissors. He cut one number out of one table and glued it into another. And even within one table a difference of 0.13 or 0.17 for this metal is no order.

*Keep.* A row of numbers that one wants to compare comes from one table. Differences below about 0.7 deserve a second table before they deserve an explanation.
:::

::: figure fig:hsb-check-class {fig=i2-09-check-which-class width=1}
For @chk:hsb-class. An ion without its name, with three halides. The two grey lines are iron(III) and mercury(II).
:::

::: check chk:hsb-class
Look at @fig:hsb-check-class. The ion has 4.49 with fluoride, 1.64 with chloride and 1.16 with bromide.

1. Which halide does it hold best?
2. Compute the step from fluoride to chloride. How many times better does it hold fluoride?
3. Between which two ions of @fig:hsb-slope does it stand?
4. The value for fluoride was measured at an ionic strength of 1.0. Does this change your answer to question 1?
:::
