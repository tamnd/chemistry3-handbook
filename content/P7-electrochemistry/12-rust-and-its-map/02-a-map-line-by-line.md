---
title: A map, line by line
---

Iron can be a metal, an ion with two or three plus charges, or an oxide. Which of them lasts in a given water? Two numbers decide it: the potential of the metal and the pH. So take a sheet of paper, write the pH along the bottom and the potential up the side. Then ask at each point: which form of iron is the lowest in energy here?

The answer divides the sheet into fields, like countries on a map. You only have to find the borders.

::: definition def:pou-map (Map of potential and pH) {lean="none: a definition"}
A **Pourbaix diagram** of a metal is a map with the pH along the bottom and the potential of the metal up the side. Each field has the name of the form of the metal that is stable there, for a chosen temperature and a chosen amount of dissolved ions.
:::

It has its name from Marcel Pourbaix, who invented such maps and made an atlas of them [@wikipediapourbaix2026]. Each border is a law of Nernst, and you know that law since Chapter 5.

## Three kinds of lines {#sec:pou-three-kinds}

Look at what crosses when one form turns into the other. Do electrons cross? Do hydrogen ions take part? There are three cases, and each gives its own kind of line.

::: figure fig:pou-three-kinds-of-lines {fig=p7-12-three-kinds-of-lines width=1}
Only electrons, only hydrogen ions, or both. The direction of the line follows from what crosses, before you know a single number.
:::

If only electrons cross, the pH does not matter, and the line is level. If only $\ce{H+}$ takes part, the potential does not matter, and the line stands upright. If both take part, the line leans.

## A level line {#sec:pou-level-line}

Begin with the border between iron and its ions:
$$ \ce{Fe^2+(aq) + 2e- -> Fe(s)}. $$
No hydrogen ion is in it. So one number is enough, the potential for a chosen amount of $\ce{Fe^2+}$.

Which amount? A beaker of clean water has no iron in it at all, and by Nernst any iron would then dissolve a little. We need an agreement: we say "it dissolves" when more than $10^{-6}$ mol/L would be in the water. That is \qty{0.06}{mg} in a litre. People who draw such maps have used this amount for a long time, and we do the same. It is a choice and not a law, and you will see below what another choice does.

::: example ex:pou-iron-line (The first line)
Where is the border between iron and $\ce{Fe^2+}$ with $10^{-6}$ mol/L?

*The table.* The Gibbs energy of formation of $\ce{Fe^2+(aq)}$ is −78.90 kJ/mol [@wagman1968], so $E^\circ = \frac{-78{,}900}{2 \times 96{,}485} = \qty{-0.409}{V}$.

*The amount.* Two electrons cross, so each factor of ten moves the line by $59.16/2 = \qty{29.6}{mV}$. Six factors of ten make $6 \times 0.02958 = \qty{0.177}{V}$, downward, because the oxidized form is thin.
$$ E = -\qty{0.409}{} - \qty{0.177}{} = \qty{-0.586}{V}. $$

*Read it.* Below −0.586 V the metal stays, and above it the metal goes into the water, at any pH.
:::

::: figure fig:pou-first-line {fig=p7-12-first-line width=0.85}
The first border on an empty map. Computed from [@wagman1968] for $10^{-6}$ mol/L and 25 °C. We take each activity as equal to the concentration.
:::

## An upright line {#sec:pou-upright-line}

Now a border without electrons. At a high potential iron has lost three electrons, and it can be an ion or an oxide:
$$ \ce{Fe2O3(s) + 6H+(aq) -> 2Fe^3+(aq) + 3H2O(l)}. $$
Nothing here gives or takes an electron. An acid dissolves an oxide, as you know it from limescale. So the voltmeter has no say. Only the pH decides, and the border is upright.

The Gibbs energy of this reaction is +21.4 kJ/mol [@wagman1968], and $\lg K = -3.75$. With $K = [\ce{Fe^3+}]^2/[\ce{H+}]^6$ we get $-3.75 = 2 \times (-6) + 6\,\mathrm{pH}$, so the border stands at pH 1.37. To the right of it $\ce{Fe^3+}$ falls out as a solid. This is why you see yellow iron water only in strong acid.

::: figure fig:pou-upright-line {fig=p7-12-upright-line width=0.85}
The second kind. The border between dissolved $\ce{Fe^3+}$ and solid $\ce{Fe2O3}$ stands at pH 1.37 and does not care about the potential. Computed as in @fig:pou-first-line.
:::

## A line that leans {#sec:pou-leaning-line}

Most borders have both. When an oxide gives its metal back to the water as $\ce{Fe^2+}$, it takes electrons, and its oxygen needs hydrogen ions to become water:
$$ \ce{Fe2O3(s) + 6H+(aq) + 2e- -> 2Fe^2+(aq) + 3H2O(l)}. $$

::: derivation der:pou-slope-of-a-line (How much a border leans) {lean="none: the law of Nernst is the premise, and the slope is one line of algebra"}
We want the potential of a border when $m$ hydrogen ions and $z$ electrons go in on the left side.

*Step 1. The law of Nernst.* For the reaction $\text{ox} + m\,\ce{H+} + z\,\ce{e-} \rightarrow \text{red} + \text{water}$ it says
$$ E = E^\circ - \frac{RT}{zF}\ln\frac{Q}{[\ce{H+}]^m}, $$
where $Q$ holds the ions of the metal, and solids and water count as 1.

*Step 2. Take the pH out.* Because $\ln[\ce{H+}]^m = -m\,\mathrm{pH}\,\ln 10$,
$$ E = E^\circ - \frac{RT\ln 10}{zF}\lg Q - \frac{m}{z}\,\frac{RT\ln 10}{F}\,\mathrm{pH}. $$ {#eq:pou-border}

*Step 3. Read the slope.* At 25 °C the border falls by $\frac{m}{z} \times 59.16$ mV for each unit of pH. With $m = 0$ it is level. With $z = 0$ there is no $E$ at all, and the line is upright.
:::

So you can read the slope from the equation, without any table. Count the $\ce{H+}$ and divide by the electrons.

::: example ex:pou-leaning-line (Six hydrogen ions and two electrons)
Where is the border between $\ce{Fe2O3}$ and $\ce{Fe^2+}$?

*The slope.* $m/z = 6/2 = 3$, so the line falls by $3 \times 59.16 = \qty{177.5}{mV}$ for each unit of pH. This is steep.

*The start.* The Gibbs energy of the reaction is −127.0 kJ/mol [@wagman1968], so $E^\circ = 127{,}000/(2 \times 96{,}485) = \qty{0.658}{V}$. For two ions of $\ce{Fe^2+}$ with $10^{-6}$ mol/L we have $\lg Q = -12$, and this lifts the line by $12 \times 0.02958 = \qty{0.355}{V}$:
$$ E = \qty{1.013}{} - \qty{0.1775}{}\,\mathrm{pH}. $$

*A test.* At pH 7 this is −0.230 V. So neutral water with more than this keeps rust as rust. Below it rust can go into solution. Mud without air, deep in a lake, does this to the iron in it.
:::

::: figure fig:pou-leaning-line {fig=p7-12-leaning-line width=0.85}
The third kind. The border falls by 0.1775 V for each unit of pH, because six hydrogen ions go with two electrons. Computed as in @fig:pou-first-line.
:::

## Fields that meet {#sec:pou-fields-that-meet}

Iron has one more solid that matters, black magnetite, $\ce{Fe3O4}$. It lies between the metal and $\ce{Fe2O3}$. With it the map has seven borders. You do not need seven tables. Two borders that cross at a point fix a third one, because at that point three forms are equal in energy.

::: figure fig:pou-close-the-fields {fig=p7-12-close-the-fields width=1 interactive=close-the-fields}
The lines come one after the other, and the fields close. The last picture is the map of iron. On paper you see four stages, and on the site you add one border at a time. Each border ends where a third form takes over. Computed from [@wagman1968].
:::

::: example ex:pou-three-meet (Where three forms meet)
Where do iron, $\ce{Fe^2+}$ and $\ce{Fe3O4}$ meet, and where do $\ce{Fe^2+}$, $\ce{Fe3O4}$ and $\ce{Fe2O3}$ meet?

*The lines.* The border of magnetite and iron is $E = -0.087 - 0.0592\,\mathrm{pH}$ (eight $\ce{H+}$ and eight electrons). That of $\ce{Fe2O3}$ and magnetite is $E = 0.214 - 0.0592\,\mathrm{pH}$ (two and two).

*The first point.* Iron and $\ce{Fe^2+}$ are at −0.586 V. So $-0.087 - 0.0592\,\mathrm{pH} = -0.586$, and pH = 8.45.

*The second point.* $1.013 - 0.1775\,\mathrm{pH} = 0.214 - 0.0592\,\mathrm{pH}$ gives pH = 6.75, and there $E = \qty{-0.185}{V}$.

*Another way.* The border of $\ce{Fe3O4}$ and $\ce{Fe^2+}$ is $E = 1.412 - 0.2366\,\mathrm{pH}$. Put in 8.45 and 6.75. You get −0.587 and −0.185 V, so it goes through both points.
:::

::: figure fig:pou-three-fields-meet {fig=p7-12-three-fields-meet width=0.9}
The two meeting points of @ex:pou-three-meet, enlarged. At each of them three forms of iron are equally low in energy. Between them the field of magnetite ends in a wedge.
:::

What if you choose another amount of dissolved iron? Then each border with an ion moves, and the borders between two solids stay.

::: figure fig:pou-other-amount-other-line {fig=p7-12-other-amount-other-line width=0.95}
The map for $10^{-6}$ mol/L (solid) and for $10^{-2}$ mol/L (dashed). With more iron in the water the field of $\ce{Fe^2+}$ shrinks from two sides, by two units of pH at its two corners. Computed from [@wagman1968].
:::

So a map without its amount is half a map. Look for the number in the caption before you use one from a book.

There is a second source of doubt, and it is larger than you may expect. The table of the NBS has −78.90 kJ/mol for $\ce{Fe^2+(aq)}$. A table of the Geological Survey of the United States from 1995 has −90.0 ± 2.0 [@robie1995]. That is 11 kJ/mol, or \qty{58}{mV}. The field of $\ce{Fe^2+}$ grows, and its right edge moves by a whole unit of pH. @exr:pou-another-iron lets you draw it. We keep the older table in this book, so that all our potentials fit together.

::: figure fig:pou-check-which-line {fig=p7-12-check-which-line width=1}
For the check below. Four equations and four directions, mixed up.
:::

::: check chk:a-map-line-by-line
1. Join each equation of @fig:pou-check-which-line with its line: level, upright, falling by 59 mV, falling by 118 mV.
2. The line of $\ce{Fe^2+}$ and iron ends at pH 8.45. What would happen if you drew it farther to the right?
3. You raise the temperature to 60 °C. Does the slope of a leaning line grow or shrink? By how much for $m = z$? Use $\frac{RT}{F}\ln 10 = \qty{66.1}{mV}$.
4. Can a border on such a map *rise* from left to right? What would have to stand on which side?
:::

You have a map with countries on it. Now the water comes in, for iron never meets potential and pH without it. Water, too, has borders, and they decide what a piece of iron can do in a glass.
