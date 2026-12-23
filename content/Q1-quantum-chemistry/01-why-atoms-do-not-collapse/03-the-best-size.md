---
title: The best size
---

Let the electron come nearer. It gains energy from the pull, and it pays for the smaller room. We need two columns and their sum.

## Two costs, one sum {#sec:col-two-costs}

The energy of the pull is $-e^2/(4\pi\varepsilon_0 r)$, or $-1440/r$ in electronvolts when $r$ is in picometres. The price of the room is $38\,100/r^2$. The sum of the two is
$$ E(r) \approx \frac{\hbar^2}{2m_\mathrm{e}r^2} - \frac{e^2}{4\pi\varepsilon_0 r}. $$ {#eq:col-sum}

::: example ex:col-five-rooms (Five rooms, side by side)
Take a room of 53 pm, two that are smaller, and two that are larger. We compute the price, the pull and the sum.

| $r$, pm | price, eV | pull, eV | sum, eV |
| ---: | ---: | ---: | ---: |
| 13.2 | 217.7 | −108.8 | +108.8 |
| 26.5 | 54.4 | −54.4 | 0.0 |
| 52.9 | 13.6 | −27.2 | −13.6 |
| 105.8 | 3.4 | −13.6 | −10.2 |
| 211.7 | 0.9 | −6.8 | −6.0 |

From the last line up to the third, the pull gains more than the room costs. From the third line to the second the room costs 41 eV more, and the pull gives only 27 eV. The step does not pay.
:::

::: figure fig:col-five-rooms {fig=q1-01-five-rooms-table width=1}
The five rooms with bars. Red goes up and must be paid. Green goes down and is gained. The mark is the sum.
:::

Each time the room is halved, the pull doubles and the price goes up four times. A thing that grows four times always overtakes a thing that doubles. It does not matter how strong the pull is at the start. *Near the nucleus the price always wins.* Far out the pull always wins, for the same reason read backwards. So somewhere between there must be a best place (@fig:col-two-costs).

::: figure fig:col-two-costs {fig=q1-01-two-costs-one-sum width=1}
The two costs and their sum for hydrogen. The sum has one lowest place, at 52.9 pm and −13.6 eV.
:::

Here is the answer to the riddle of the chapter. The electron does not stop because something pushes it back. It stops because every step from the best place, in or out, would need energy, and nobody gives it. For the same reason it sends out no light: a photon needs energy, and there is no lower place to fall to. In @fig:col-ball you can push the size away from its best place.

::: figure fig:col-ball {fig=q1-01-ball-in-the-cost-valley width=1 interactive=ball-in-the-cost-valley}
Push the size away from the best place. Inside, the price grows faster than the pull. Outside, the pull is lost faster than the price falls.
:::

## The lowest place, exactly {#sec:col-lowest-place}

In a table you can only look for the lowest place. With a derivative you can compute it. F1 has all you need: at the lowest point the slope is zero (@sec:slo-flat).

::: derivation der:col-best-size (The size of the hydrogen atom) {lean="none: the minimum of A/r^2 - B/r for positive r, elementary; the input is an estimate"}
Write $A = \hbar^2/(2m_\mathrm{e})$ and $B = e^2/(4\pi\varepsilon_0)$, so that $E = A r^{-2} - B r^{-1}$. The rule for powers gives the slope
$$ \frac{\mathrm{d}E}{\mathrm{d}r} = -\frac{2A}{r^3} + \frac{B}{r^2} = \frac{B}{r^3}\left(r - \frac{2A}{B}\right). $$
For a small $r$ the bracket is negative, and the energy goes down on the way out. For a large $r$ it is positive. The slope is zero at one place only:
$$ r = \frac{2A}{B} = \frac{4\pi\varepsilon_0\hbar^2}{m_\mathrm{e}e^2} = a_0. $$ {#eq:col-a-zero}
Put this into the energy. The price is $A/r^2 = B^2/(4A)$, and the pull is $-B/r = -B^2/(2A)$. So
$$ E = -\frac{B^2}{4A} = -\frac{m_\mathrm{e}}{2\hbar^2}\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2. $$ {#eq:col-best-energy}
:::

Now the numbers. $r = 2 \times 38\,100/1440 = 52.9$ pm, and $E = -1440^2/(4 \times 38\,100) = -13.6$ eV. This length is the *Bohr radius* $a_0$. P1 met it as the first circle of Bohr. Here it is no circle. It is the size at which two costs together are smallest.

::: figure fig:col-slope-zero {fig=q1-01-slope-is-zero-here width=0.8}
The slope of the sum. It is steep and negative near the nucleus, crosses zero at 52.9 pm and then stays small.
:::

You can do it without a derivative, too. The trick is a complete square, and @exr:col-without-derivative takes you through it.

## Look at what came out {#sec:col-what-came-out}

::: law law:col-half (At the lowest place) {lean="none: it follows from the slope of the sum, in the text above"}
At the lowest place of @eq:col-sum the energy of motion is $+13.6$ eV, the energy of the pull is $-27.2$ eV, and the sum is $-13.6$ eV. The three stand as $+1$ to $-2$ to $-1$.
:::

::: figure fig:col-half {fig=q1-01-half-and-minus-one width=0.7}
The three energies at the lowest place. The sum is half of the pull, and it is the energy of motion with a minus sign.
:::

This comes from the powers and not from the numbers. When a price goes with $1/r^2$ and a pull with $1/r$, the lowest place always has these shares. The exact theory keeps them, for each atom, and for each molecule in its best shape. This is the *virial theorem*, and Chapter 10 needs it to say what a bond is made of. Keep one thing in mind until then: when an electron is bound more strongly, its energy of motion goes *up*.

::: figure fig:col-constants {fig=q1-01-constants-in-the-size width=0.85}
Which constant makes the atom larger, and which makes it smaller. Each stands in @eq:col-a-zero.
:::

Look at the constants in @eq:col-a-zero (@fig:col-constants). A larger charge pulls more strongly, and the atom shrinks. A heavier electron pays less for its room, and the atom shrinks too. And $\hbar$ stands on top, squared. If $\hbar$ were zero, a small room would cost nothing, and the atom would have the size zero. So the atoms of your chair have a size *because* $\hbar$ is not zero. The missing constant of Section 1 is found, and it does what we wanted. It makes a length out of a charge and a mass.

::: figure fig:col-if-planck {fig=q1-01-if-planck-were-larger width=1 interactive=if-planck-were-larger}
Change the constant of Planck or the mass of the electron. How large is the atom, and how strongly does it hold its electron?
:::

## Is it right? {#sec:col-is-it-right}

The energy can be tested. The light of hydrogen has told us how much is needed to take the electron away from the lowest level: 13.598 eV. This number is from wavelengths, and nothing of our sum is in it. We found 13.606 (@fig:col-found-measured). The small rest of 0.007 eV has a reason, and you will find it in the next section.

::: figure fig:col-found-measured {fig=q1-01-measured-against-found width=0.85}
The energy that frees the electron of hydrogen. Above, the whole scale. Below, the same place 500 times as large.
:::

The size is harder to test. An atom has no edge where you could put a ruler. But two hydrogen atoms in a molecule are 74 pm apart, from nucleus to nucleus, and this has been measured. A cloud with a size of 53 pm around each of them fits this well. An atom that is ten times larger or smaller would not.

There is one question that you should ask now, and it is not a comfortable one. We said "about" several times. The room was "about" $r$, and the longest wave was taken "once round". How can such a rough sum give 13.6 and not 5 or 40? A part of the answer is luck, and Section 5 says which part.

::: check chk:the-best-size
1. Why does the price win near the nucleus, however strong the pull is?
2. What are the price, the pull and the sum at 80 pm? Use 38 100 and 1440.
3. @fig:col-check-lowest has the sum for an atom that is not hydrogen. Read the size and the energy at the lowest place.
4. An electron in a hydrogen atom has the energy $-13.6$ eV. How large is its energy of motion, on average?
:::

::: figure fig:col-check-lowest {fig=q1-01-check-lowest-place width=0.8}
For the check question 3. The sum of two costs for an unknown atom with one electron.
:::

One sum, one atom. The sum has a charge and a mass in it, and both can be changed.
