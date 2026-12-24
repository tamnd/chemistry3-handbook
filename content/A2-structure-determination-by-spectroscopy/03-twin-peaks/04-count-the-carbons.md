---
title: Count the Carbons
---

The halogens shout. Carbon whispers. Beside each tall peak of an organic ion stands a tiny one, a single unit higher, and it is easy to overlook. It holds a number that every chemist wants to have.

## The small neighbour at M+1 {#sec:twp-m-plus-one}

About one carbon atom of a hundred is ¹³C. In a molecule with one carbon atom, the heavy version is rare. In a molecule with twenty carbon atoms there are twenty places where it can sit, so a heavy version is twenty times as likely. F1 did this count for one substance (@ex:cha-carbon). Now it becomes a tool.

Use @thm:twp-binomial with $n$ carbon atoms and $d = 1$. The first step is
$$ \frac{\text{M+1}}{\text{M}} = n\,\frac{q}{p} = n \cdot \frac{\qty{0.0107}{}}{\qty{0.9893}{}} = \qty{0.0108}{}\,n. $$ {#eq:twp-carbon}

*Each carbon atom adds 1.08 percent to M+1.* Divide the height of M+1, in percent of M, by 1.08, and you have the number of carbon atoms (@fig:twp-m-plus-one).

::: figure fig:twp-m-plus-one {fig=a2-03-m-plus-one width=1}
The line with which you count. Thick: M+1 in percent of M. It goes up by 1.08 for each carbon atom and has no end. Thin: the heights of M and M+1 as a printed spectrum shows them, with the tallest peak at 100. Where the thin lines cross, the neighbour takes over. Computed for carbon only.
:::

The other elements add little. Nitrogen gives 0.37 percent for each atom, sulfur 0.79, and hydrogen only 0.012. For a first estimate you forget them. If you know that there are three nitrogen atoms, you subtract 1.1 first.

::: example ex:twp-six-carbons (Six carbon atoms)
Six carbon atoms should give $6 \times 1.08 = 6.5$ percent. The record of benzene, $\ce{C6H6}$, has 6.58 at 79 when 78 is set to 100 [@empaei2025]. Read it backwards: $6.58/1.08 = 6.1$, so six carbon atoms.

A second molecule has M+1 at 10.8 percent. That is ten carbon atoms, and $\ce{C10H8}$ would be one candidate.

How sure is "ten"? An error of one point in the height is nearly one carbon atom, because 1 divided by 1.08 is 0.92. Look at chlorobenzene, $\ce{C6H5Cl}$, from the same instrument. Its M+1 has 5.76 percent, and that gives 5.3 carbon atoms. The molecule has six. So a careful reader writes "five or six, perhaps seven", and not "five".
:::

Benzene may cause cancer. Chlorobenzene catches fire and is harmful to breathe [@pubchem2026]. We have the two records and no bottle.

There is a second limit. The share of ¹³C is not the same in all things that contain carbon. F1 worked with 1.06 percent and gave an uncertainty of 0.06, and this chapter uses the 1.07 of the table that we took for all elements. For ten carbon atoms you will not see the difference. For fifty atoms the uncertainty of the share is worth about three carbon atoms. So the rule is good for small molecules, and for large ones it says "about".

## When the neighbour is taller {#sec:twp-overtake}

::: example ex:twp-hundred-carbons (A hundred carbon atoms)
With $n = 100$, @eq:twp-carbon gives 108 percent. M+1 is *taller* than M! Set the tallest peak to 100 and M has $100/1.082 = 92.5$. Here we counted the carbon atoms only.

M is not small because something went wrong. It is the chance that *all* hundred carbon atoms are light, and this is $0.9893^{100} = 0.341$. Only a third of the molecules is without any ¹³C.
:::

From 93 carbon atoms on, the most common ion is not the lightest one. A protein has thousands of carbon atoms. Its lightest ion is so rare that nobody finds the peak, and people read the mass from the middle of the hill. Move the slider of @fig:twp-slider and watch the hill form.

::: figure fig:twp-slider {fig=a2-03-carbon-slider width=1 interactive=carbon-slider}
Four stops on a slider that goes from 1 to 120 carbon atoms. The pattern starts as one bar with a small neighbour, and it ends as a hill. Computed for carbon only.
:::

## The sulfur in the corner {#sec:twp-sulfur}

Now go one step further to the right. For a molecule with C, H, N and O, M+2 is tiny. Two ¹³C atoms at once are rare: with ten carbon atoms they give 0.5 percent. One ¹⁸O gives 0.2 percent for each oxygen atom. So if a small molecule has 4 or 5 percent at M+2, something else is inside.

::: example ex:twp-sulfur (Carbon oxide sulfide)
The record of carbon oxide sulfide, $\ce{COS}$, has the heights 100, 1.91 and 4.70 at 60, 61 and 62 [@empaei2025]. Add up what the table of @sec:twp-shares allows.

- M+1: ¹³C 1.08, ³³S 0.79 and ¹⁷O 0.04, together 1.91.
- M+2: ³⁴S 4.47 and ¹⁸O 0.21, together 4.68.

Both fit. Only the rule for carbon is led astray here: 1.91 divided by 1.08 gives two carbon atoms, and there is one. Sulfur also adds to M+1.
:::

::: figure fig:twp-sulfur {fig=a2-03-sulfur-in-the-corner width=1}
Carbon oxide sulfide. Left: the three bars on the usual scale. Right: the two small ones under a lens, and what they are made of. Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__COS of MassBank, CC BY; we drew the bars again from the list.
:::

The gas is toxic to breathe and catches fire easily [@pubchem2026]. In a spectrum it is a good teacher, because its decimals tell the same story. The peak at 62 stands 1.9958 u above the peak at 60. The step from ³²S to ³⁴S is 1.9958 u. Two ¹³C would make 2.0067 u and one ¹⁸O would make 2.0042 u. A good instrument can see this difference, and then the height and the mass both say sulfur.

But be careful with large molecules. Two ¹³C atoms give
$$ \frac{\text{M+2}}{\text{M}} = \frac{n(n-1)}{2}\cdot \qty{0.0108}{}^2. $$ {#eq:twp-two-heavy}
At 10 carbon atoms this is 0.5 percent, at 20 it is 2.2, and at 28 it is 4.4: as much as one sulfur atom. So you first read the carbon atoms from M+1. Then you compute what they give at M+2, and only what is left over may speak for sulfur.

::: check chk:twp-count-carbons
@fig:twp-check-carbons has two groups of peaks without any halogen.

1. How many carbon atoms do you read from each of them?
2. By how much may you be off, if each height is good to one point?
3. Group B has 5.9 percent at M+2. How much of this can the carbon atoms explain? What about the rest?
:::

::: figure fig:twp-check-carbons {fig=a2-03-check-count-carbons width=1}
Two groups for @chk:twp-count-carbons. The small bars are drawn again with ten times their height. A measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__BENZENE of MassBank, CC BY; we drew the bars again from the list. B is computed for a formula that stands in the answers.
:::
