---
title: Read the head of a table
---

What is the 2.296 in the table? It is not a diffusion coefficient. A diffusion coefficient has a unit, and this is a bare number. The author has taken away the unit and a power of ten, so that they are not printed twelve times in one column. What was taken away stands in the head. To read a table is to put it back.

But how? For that you must know what a value with a unit is.

## A sign that nobody writes {#sec:uni-hidden-sign}

::: definition def:uni-quantity-value (Quantity value) {lean="none: a definition of words, with nothing to prove"}
A **quantity value** is a number times a unit [@sibrochure2019, section 5.4.1]:
$$ \text{quantity} = \text{number} \times \text{unit}. $$ {#eq:uni-product}
:::

"25 cm" means 25 times one centimetre. The times sign is there, though nobody writes it. So the unit is a factor, like the $a$ in $25a$, and you may do with it all that you do with a letter: multiply it, cancel it, square it. @sec:a-number-times-a-unit starts from the same sentence and asks how a measurement makes the number.

A factor can be moved to the other side:
$$ \frac{\text{quantity}}{\text{unit}} = \text{number}. $$ {#eq:uni-number}

All tables rest on this small step. Divide 25 cm by 1 cm, and 25 is left. Divide it by 1 m, and you have 0.25. A pure number comes out each time, and a pure number is what a table can print.

## The head is one side of an equation {#sec:uni-head-equation}

Here is a part of the table again, with a head that follows @eq:uni-number:

| $t/\text{°C}$ | 0 | 20 | 25 | 40 | 60 | 80 | 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $D/(10^{-9}\,\mathrm{m^2/s})$ | 1.130 | 2.022 | 2.296 | 3.240 | 4.772 | 6.582 | 8.623 |

The diffusion coefficient of water at normal pressure, measured by A. J. Easteal and others in 1989 and collected with the results of eight other papers in [@dietrich2018].

Read each cell as an equation. On the left stands the head of its row, on the right stands the number:
$$ \frac{D}{10^{-9}\,\mathrm{m^2/s}} = \qty{2.296}{}. $$
What is $D$? Multiply both sides by the thing below the line. It leaves the left side and arrives on the right:
$$ D = \qty{2.296}{} \times 10^{-9}\,\mathrm{m^2/s}. $$

That is all. You need no rule about "to the left" or "to the right", and you do not have to guess what the author meant. @fig:uni-head-as-equation shows the two steps.

::: figure fig:uni-head-as-equation {fig=f1-01-head-as-equation width=1}
From a cell of a table to the quantity. Write "head = number", and solve for the quantity as in any equation.
:::

Now go to the table of the opening. Its head is "$D \times 10^9$, m²/s". Read it in the same way. The author has multiplied $D$ by $10^9$, and what came out was 2.296 m²/s:
$$ D \times 10^9 = \qty{2.296}{}\,\mathrm{m^2/s}, \qquad\text{so}\qquad D = \frac{\qty{2.296}{}\,\mathrm{m^2/s}}{10^9} = \qty{2.296}{} \times 10^{-9}\,\mathrm{m^2/s}. $$
Ben is right, if the author kept this rule. The factor in the head tells you what *was done* to the quantity, before it came into the table. It is not an order to you to do it again.

## Three heads for one number {#sec:uni-three-heads}

The rule is good, but not every author keeps it. @fig:uni-three-heads has three heads for the same column. You will meet all three.

::: figure fig:uni-three-heads {fig=f1-01-three-heads width=1 interactive=read-the-head}
One number below three heads. In (a) and (b) the power of ten belongs to a definite partner, and there is one way to read it. In (c) it hangs in the air.
:::

In (a) the power stands with the $D$. In (b) it stands with the unit, below the line. Look at the signs. The power is $10^9$ in (a) and $10^{-9}$ in (b), and still both say the same. A factor that goes from the top to the bottom of a fraction changes the sign of its power.

In (c) nobody can tell. If "×10⁹" belongs to the symbol before it, Ben is right. If it belongs to the unit after it, then the unit is $10^9$ m²/s, and Anna is right. Such a head is a trap, and the reader is not to blame for it.

What do you do when you meet one? Look for a value that you know. Or ask whether the size is possible at all. For $D$ we do this in @sec:the-units-check-the-equation. And in your own tables write (a) or (b), so that nobody has to ask.

::: example ex:uni-read-head (A constant for a gas that falls apart)
*In a table on the gas* $\ce{N2O5}$ *the head of a column is* $10^5\,k/\mathrm{s^{-1}}$*, and at 25 °C stands 3.38 [@daniels1921]. What is* $k$*, and is the size possible?*

The cell says $10^5\,k/\mathrm{s^{-1}} = 3.38$. Solve it for $k$:
$$ k = \qty{3.38}{} \times 10^{-5}\,\mathrm{s^{-1}}. $$
A half-life is $\ln 2$ divided by $k$ (@sec:straight-lines-from-curves), so it is $0.693/(\qty{3.38e-5}{1/s}) = \qty{2.05e4}{s}$, or 5.7 hours.

*Test:* The other reading, $3.38 \times 10^{5}\,\mathrm{s^{-1}}$, gives a half-life of two millionths of a second. Daniels and Johnston read a pressure gauge every few minutes for hours. With such a gas there would have been nothing left to read.
:::

## The power catches the prefix too {#sec:uni-prefix-power}

There is a way to write $D$ with no power of ten at all: 2.296 µm²/ms. Is that the same?

A prefix is a number. Micro means $10^{-6}$, and milli means $10^{-3}$. But what does the small 2 in µm² belong to? The rule of the SI is clear: the prefix and the unit are one new unit, and the power belongs to both [@sibrochure2019, section 3]:
$$ 1\,\text{µm}^2 = (1\,\text{µm})^2 = (10^{-6}\,\mathrm{m})^2 = 10^{-12}\,\mathrm{m^2}. $$
It is a square with sides of a micrometre, and not a millionth of a square metre. @fig:uni-square-millimetre shows the same thing with a millimetre.

::: figure fig:uni-square-millimetre {fig=f1-01-square-millimetre width=0.85}
A square centimetre, drawn larger. A millimetre is a tenth of a centimetre, but a square millimetre is not a tenth of a square centimetre. It is a tenth of a tenth. A prefix under a square counts twice.
:::

Now the test:
$$ \qty{2.296}{}\,\frac{\text{µm}^2}{\mathrm{ms}} = \qty{2.296}{} \times \frac{10^{-12}\,\mathrm{m^2}}{10^{-3}\,\mathrm{s}} = \qty{2.296}{} \times 10^{-9}\,\mathrm{m^2/s}. $$
It is the same. The table of the source is printed in this unit, and its author wrote below the head what one unit of it is in m²/s. That costs one line, and it saves the reader from Anna's mistake.

With a volume the prefix counts three times. So $\qty{1}{cm^3} = 10^{-6}\,\mathrm{m^3}$, and a litre, which is $1000\,\mathrm{cm^3}$, is $10^{-3}\,\mathrm{m^3}$. You will need both in a moment.

@fig:uni-water-three-views puts the pieces together: what you see, what the molecules do, and how it is written.

::: figure fig:uni-water-three-views {fig=f1-01-water-three-views width=1}
Water at 25 °C, three times. The glass shows nothing. The molecule wanders. The quantity is a number times a unit, and a table prints only the number.
:::

::: remark rem:uni-digits (How many digits?)
Nothing in this chapter says how many digits of a result are worth writing. We keep enough of them that you can check our steps. The rule comes in @sec:digits-follow-the-doubt.
:::

::: check chk:read-the-head
1. The head of a column is $\eta/(\text{µPa s})$, and in a cell stands 890.0. What is $\eta$ in Pa s?
2. A head says $10^3\,c/(\mathrm{mol/L})$, and a cell has 2.5. What is $c$?
3. You have $c = 0.00042$ mol/L and want a 4.2 in the cell. Which two heads can you write, one with the power beside the $c$ and one with the power beside the unit?
4. How many cubic micrometres are in a cubic millimetre?
:::
