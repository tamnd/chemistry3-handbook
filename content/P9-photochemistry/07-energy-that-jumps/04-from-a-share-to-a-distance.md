---
title: From a Share to a Distance
---

So far we knew the distance and asked for the share. In the laboratory it is the other way round. A share is measured, and the distance is wanted.

## Read the curve from the side {#sec:rul-from-the-side}

::: figure fig:rul-share-to-distance {fig=p9-07-share-to-distance width=1}
The same curve, read from the side. Go in at the share on the left and come down at the distance. The three marks belong to @ex:rul-share-to-distance. A model with $R_0$ = 5.85 nm.
:::

Solve @eq:rul-share for the distance. Turn both sides upside down, take away one, and take the sixth root:

$$ r = R_0\left(\frac{1}{\Phi_\mathrm{T}} - 1\right)^{1/6} . $$ {#eq:rul-distance}

A pocket calculator without a key for the sixth root can take the square root first and then the cube root. The order does not matter.

::: example ex:rul-share-to-distance (Three shares, three distances)
*The question.* For mTurquoise2 and mVenus $R_0$ = 5.85 nm. Three samples show shares of 0.8, 0.5 and 0.2. How far apart are the two proteins?

*Guess first.* The first is nearer than 5.85 nm, the second is just there, and the third is farther.

*Work.*

- For 0.8: $1/0.8 - 1 = 0.25$, the sixth root is 0.794, and $r$ = 4.6 nm.
- For 0.5: $1/0.5 - 1 = 1$, and $r$ = 5.9 nm.
- For 0.2: $1/0.2 - 1 = 4$, the sixth root is 1.26, and $r$ = 7.4 nm.

*Look back.* The share fell from 0.8 to 0.2, by a factor of four. The distance grew by 1.6. Put 7.4 nm back into @eq:rul-share as a test: $(7.4/5.85)^6 = 4.1$, and the share is 0.20.
:::

## How wrong can it be? {#sec:rul-doubt}

No share is exact. Say it is 0.50 with a doubt of 0.05. Which doubt does the distance have?

::: derivation der:rul-doubt (From the doubt of a share to the doubt of a distance) {lean="none: the slope of one function"}
**Step 1.** Write @eq:rul-share as $(r/R_0)^6 = 1/\Phi_\mathrm{T} - 1$.

**Step 2.** Change both sides a little. On the left a small change of $r$ by the share $\Delta r/r$ of itself changes the sixth power by six times this share. On the right $1/\Phi_\mathrm{T}$ changes by $\Delta\Phi_\mathrm{T}/\Phi_\mathrm{T}^2$. Without the signs,
$$ 6\,\frac{\Delta r}{r}\left(\frac{1}{\Phi_\mathrm{T}} - 1\right) = \frac{\Delta\Phi_\mathrm{T}}{\Phi_\mathrm{T}^2} . $$

**Step 3.** The bracket is $(1 - \Phi_\mathrm{T})/\Phi_\mathrm{T}$. Solve:
$$ \frac{\Delta r}{r} = \frac{\Delta\Phi_\mathrm{T}}{6\,\Phi_\mathrm{T}\,(1 - \Phi_\mathrm{T})} . $$ {#eq:rul-doubt}

**Check.** The product $\Phi_\mathrm{T}(1 - \Phi_\mathrm{T})$ is largest at one half. There the doubt is smallest. Toward 0 and toward 1 the product goes to zero, and the doubt grows beyond all limits.
:::

::: figure fig:rul-blind {fig=p9-07-where-the-ruler-is-blind width=1}
The doubt of the distance for a doubt of 0.05 in the share, computed with @eq:rul-doubt. Between 0.2 and 0.8 it stays near 3 to 5 percent. At both ends the ruler is blind. A model.
:::

The figure shows a valley with a broad floor. Between the shares 0.2 and 0.8 the ruler is good. At 0.05 and 0.95 the same small error in the share makes 18 percent of the distance. At 0.02 the formula would say 42 percent. By then the doubt is larger than the share itself, and the only honest answer is "farther than about 1.6 $R_0$, or no taker at all".

This last point is worth a stop. *A share of zero has more than one reason.* The partner may be too far away. It may be missing. It may stand across. It may be there and broken, so that it cannot take anything. The ruler does not tell these apart.

::: example ex:rul-doubt (Two doubts for one distance)
*The question.* A share of 0.50 ± 0.05 was measured with a pair that has $R_0$ = 5.9 nm. The Förster distance has a doubt of 7 percent. How far apart are the dyes, and how sure is that?

*From the share.* $0.05/(6 \times 0.5 \times 0.5) = 0.033$, or 3.3 percent. This is 0.2 nm.

*From the reach.* In @eq:rul-distance $R_0$ is a factor in front. So 7 percent in $R_0$ are 7 percent in $r$, or 0.4 nm.

*Together.* The two errors know nothing of each other. So we add their squares: $\sqrt{3.3^2 + 7^2} = 7.7$ percent, or 0.5 nm. The distance is 5.9 ± 0.5 nm.

*Look back.* The larger part of the doubt does not come from the measurement of the share. It comes from the mark on the ruler. If you measure the share ten times better, you get 7.0 percent in place of 7.7.
:::

But there is a way out for many questions. Suppose that you want to know only whether a protein gets *longer* when it binds something. You measure two shares with the same pair of dyes. If $R_0$ is wrong, it is wrong by the same factor in both, and it drops out of the ratio:

$$ \frac{r_2}{r_1} = \left(\frac{1/\Phi_{\mathrm{T},2} - 1}{1/\Phi_{\mathrm{T},1} - 1}\right)^{1/6} . $$

You met this in Chapter 5. When a reference moves, all results move with it, and their ratios stay (@sec:qyd-from-to). So a ruler of this kind is better for changes than for lengths. This holds only if the change does not touch $R_0$ itself. If the binding makes one of the dyes stick, $\kappa^2$ is no longer the same.

::: figure fig:rul-check-doubt {fig=p9-07-check-give-the-doubt width=0.95}
For @chk:rul-doubt. Three measured shares with their doubts, drawn on the curve of a pair with $R_0$ = 6.0 nm. Invented numbers.
:::

::: check chk:rul-doubt
1. In @fig:rul-check-doubt all three shares have the same doubt of 0.04. Which distance has the smallest doubt?
2. Give the distance for point B with its doubt from the share.
3. Somebody writes for point C: "the distance is 3.7 nm". What would you write?
:::
