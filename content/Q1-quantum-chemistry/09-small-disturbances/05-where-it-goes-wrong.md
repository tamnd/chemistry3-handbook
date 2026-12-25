---
title: Where it goes wrong
---

A method that you never saw failing is a method that you do not know. So take a case with an exact answer and turn the disturbance up until the method breaks.

## Small against what? {#sec:nud-small}

::: example ex:nud-exact-against-series (Two levels, exact and in orders)
*Two levels are 4 units apart, and the coupling is 1. How good is the second order, and does the next term help?*

*Exact.* The lower level falls by $\sqrt{2^2 + 1^2} - 2 = 0.2361$.

*Second order.* $b^2/D = \tfrac14 = 0.2500$. This is 6 percent too much.

*Fourth order.* The root has a next term, $-b^4/D^3 = -\tfrac1{64}$. (The third order is zero here.) The sum is 0.2344, and the error has gone down to 0.7 percent.

*Now with a coupling of 3.* Exact: 1.606. Second order: 2.250. With the fourth order: 0.984. With the sixth: 2.41. Each term makes it worse.
:::

::: figure fig:nud-exact-series {fig=q1-09-exact-and-series width=1}
The shift of the lower of two levels against the coupling, for a gap of 4. Up to a coupling of 1 the lines of all orders run together. Beyond a coupling of 2 the higher orders leave the exact curve, some of them up and some of them down.
:::

Where is the border? Look at the root $\sqrt{1 + 4b^2/D^2}$. The series of $\sqrt{1 + x}$ settles only for $x$ between −1 and 1. So the coupling must be smaller than half of the gap, $\lvert b\rvert < D/2$. In @fig:nud-exact-series this is the coupling 2. The method does not ask how large the *levels* are. You may add 1000 to both levels, and nothing changes. A disturbance of 0.1 eV is tiny for the first level of hydrogen and large for two states of a molecule that lie 0.05 eV apart.

::: proposition prop:nud-small (Small against the gap) {lean="none: a rule for the use of a method; the case of two levels is a statement on the series of a root"}
The first two orders are good when each coupling is small against the distance between the levels that it joins, $\lvert H'_{j0}\rvert \ll \lvert E_j - E_0\rvert$. The size of the levels themselves does not matter.
:::

There is a quick test for the pocket. Compute the share $H'_{j0}/(E_j - E_0)$ of the largest neighbour. With a share of 0.03, as for the tilted box, the second order is right to a tenth of a percent. With 0.25, as in the example, it is off by 6 percent. With 1 it is a guess with no value.

::: figure fig:nud-check-use {fig=q1-09-check-can-i-use-it width=1}
For question 1 of the check. Four cases, each with a gap and a coupling.
:::

## A series that turns bad {#sec:nud-turns-bad}

If the disturbance is small, do more orders always bring you nearer? For hydrogen in a field the orders are known as fractions. In hartree and with $F$ in units of the field in the atom they begin
$$ E = -\tfrac12 - \tfrac94F^2 - \tfrac{3555}{64}F^4 - \tfrac{2512779}{512}F^6 - \cdots $$ {#eq:nud-long-series}

Look at the numbers: 2.25, 55.5, 4908, and the next one is 794,000. They grow faster than any power. A small $F$ holds them down for a while, and then they win.

::: figure fig:nud-turns-bad {fig=q1-09-series-that-turns-bad width=0.95}
The size of the terms in @eq:nud-long-series for two fields. At $F = 0.05$ the terms fall until the sixth one and then grow. At $F = 0.03$ they fall until the eleventh. No field is so small that they fall forever.
:::

At $F = 0.05$ the terms are 0.0056, 0.00035, 0.000077, 0.000031, 0.000019 and 0.000016. Then they grow again: 0.000018, 0.000027, 0.000048. So the series gets better up to the sixth term, and from there each further term spoils the sum. Such a series is still useful. You stop at the smallest term, and that term tells you about how large your error is. For the field of @ex:nud-how-small the first term is right to eight digits.

Is this bad luck with some coefficients? No. It tells the truth about the atom. Go far away from the proton, to the side where the field lowers the energy. At some distance the electron has less energy there than in the atom. For $10^7$ V/m this is about 1.4 µm away. So an atom in *any* field, however weak, is not stable forever. In a weak field the time until it loses its electron is so long that nobody will see it. But the level is not a strict level any more, and a series of plain powers cannot tell you this. It tells you in its own way: it never settles.

## A good case: the family of helium {#sec:nud-helium-ions}

Chapter 8 had two electrons at one nucleus. Without the push between them each electron has $-Z^2/2$, and both together have $-Z^2$ hartree. Take the push as the disturbance. The first order is its average in the undisturbed state, and Chapter 8 computed it: $\tfrac58Z$.

For helium the push is no small thing. It adds 1.25 hartree to −4. Is there a member of the family where it *is* small? The pull of the nucleus grows with $Z^2$ and the push with $Z$. So for a large charge the push matters less and less. All members of the family have one series,
$$ \frac{E}{E_\mathrm{h}} = -Z^2 + \tfrac58Z - \qty{0.1577}{} + \frac{\qty{0.0087}{}}{Z} + \cdots $$ {#eq:nud-family}
The third number is the second order. It does not depend on $Z$, because the square of the coupling and the gap both grow with $Z^2$. It takes a long sum to find it. We computed it with 50 functions.

::: example ex:nud-ions-of-helium (Three terms and a pencil)
*How much energy takes the first electron out of helium, and out of the ions Li⁺ and Be²⁺?*

*After the loss* one electron is left, with $-Z^2/2$. So the ionization energy is
$$ E_\mathrm{i} = \tfrac12Z^2 - \tfrac58Z + \qty{0.1577}{}. $$

*Helium, $Z = 2$.* $2 - 1.25 + 0.1577 = 0.9077$ hartree, or 24.70 eV. Measured: 24.59 eV.

*Li⁺, $Z = 3$.* $4.5 - 1.875 + 0.1577 = 2.7827$ hartree, or 75.72 eV. From the database: 75.64 eV.

*Be²⁺, $Z = 4$.* $8 - 2.5 + 0.1577 = 5.6577$ hartree, or 153.95 eV. From the database: 153.90 eV.
:::

Three terms, and the error is half a percent for helium and 0.04 percent for Be²⁺. With the fourth term helium comes out at 24.58 eV. @fig:nud-ions shows the way through the orders.

::: figure fig:nud-ions {fig=q1-09-helium-ions-again width=1}
The error of the ionization energy in percent after zero, one and two orders, for helium and four of its ions. With no order there is no push at all. The larger the nuclear charge is, the faster the series comes to its goal.
:::

| Ion | No push | First order | Second order | Third order | Database |
| ---------- | -------- | -------- | -------- | -------- | -------- |
| He | 54.42 | 20.41 | 24.70 | 24.58 | 24.587 |
| Li⁺ | 122.45 | 71.43 | 75.72 | 75.64 | 75.640 |
| Be²⁺ | 217.69 | 149.66 | 153.95 | 153.89 | 153.896 |
| B³⁺ | 340.14 | 255.11 | 259.40 | 259.35 | 259.374 |
| C⁴⁺ | 489.81 | 387.76 | 392.05 | 392.01 | 392.091 |

All numbers are in eV. The last column is from the Atomic Spectra Database [@kramida2024]. Only the value of helium was measured directly. For the ions the database itself takes the best theory there is, and it says so by brackets around the number. For B³⁺ and C⁴⁺ our last column is a little too low. The reason is not the series. It is relativity, which grows fast with the nuclear charge and is not in our equation.

And at the other end, $Z = 1$? This is the ion H⁻, a proton with two electrons. The first order gives $-1 + 0.625 = -0.375$ hartree. That is *higher* than −0.5, the energy of a hydrogen atom and a free electron. By this guess H⁻ falls apart. Real H⁻ holds its second electron, though weakly. Here the push is not small against anything, and the first order gets even the question wrong whether the thing exists.

::: check chk:nud-wrong
1. In @fig:nud-check-use there are four cases. In which of them is the second order good to a few percent? In which one do you use the matrix instead?
2. A series has the terms 0.1, 0.02, 0.008, 0.006, 0.011 and 0.03. Where do you stop, and how large is the error, roughly?
3. Why does the series of @eq:nud-family work better for C⁴⁺ than for helium?
4. A colleague adds the fourth order to a second-order result and is alarmed, because the energy changes by as much as in the second order. What do you tell him?
:::
