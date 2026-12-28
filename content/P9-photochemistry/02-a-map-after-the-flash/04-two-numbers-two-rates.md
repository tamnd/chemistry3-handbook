---
title: Two Numbers, Two Rates
---

In the last section we knew the speeds and computed the yield. A laboratory goes the other way. It can measure a yield and it can measure a lifetime. Nobody can look at a molecule and read a rate constant from it.

Luckily two numbers are enough for two rate constants. Put all the ways without light into one basket and call its rate constant $k_\mathrm{nr}$, for "not radiative". In our dye that is $k_\mathrm{nr} = k_\mathrm{ic} + k_\mathrm{isc}$.

::: derivation der:jab-natural (Two rates from a yield and a lifetime) {lean="none: a product and a difference"}
**What we want.** $k_\mathrm{f}$ and $k_\mathrm{nr}$ from the measured $\Phi_\mathrm{f}$ and $\tau$.

**Step 1.** By @eq:jab-shares the yield is $\Phi_\mathrm{f} = k_\mathrm{f}/(k_\mathrm{f} + k_\mathrm{nr})$. By @eq:jab-decay the bottom is $1/\tau$. So $\Phi_\mathrm{f} = k_\mathrm{f}\,\tau$, and
$$ k_\mathrm{f} = \frac{\Phi_\mathrm{f}}{\tau} . $$ {#eq:jab-natural}

**Step 2.** The shares add up to 1. So the dark share is $1 - \Phi_\mathrm{f}$, and in the same way
$$ k_\mathrm{nr} = \frac{1 - \Phi_\mathrm{f}}{\tau} . $$ {#eq:jab-dark}

**Check.** Add the two. The yield drops out, and $k_\mathrm{f} + k_\mathrm{nr} = 1/\tau$.
:::

::: figure fig:jab-two-to-two {fig=p9-02-from-two-to-two width=1}
Two measured numbers go in, and two rate constants come out.
:::

::: example ex:jab-quinine (The glow of tonic water)
*The question.* Quinine is the bitter substance of tonic water. In dilute acid, with light of 347.5 nm, its yield is 0.546 and its lifetime 19.2 ns [@velapoldi1980]. How quickly does it shine, and how quickly does it lose?

*Work.*

$$ k_\mathrm{f} = \frac{\qty{0.546}{}}{\qty{19.2}{} \times 10^{-9}\ \mathrm{s}} = \qty{2.84}{} \times 10^{7}\ \mathrm{s^{-1}}, \qquad k_\mathrm{nr} = \frac{\qty{0.454}{}}{\qty{19.2}{} \times 10^{-9}\ \mathrm{s}} = \qty{2.36}{} \times 10^{7}\ \mathrm{s^{-1}} . $$

*Look back.* The two are nearly the same, so about half the molecules should glow. They do. And how long would quinine live if it could only shine? Then $\tau$ would be $1/k_\mathrm{f} = 35.2$ ns.
:::

This last time has a name. It is the *natural lifetime*, $\tau_\mathrm{n} = 1/k_\mathrm{f}$. No molecule in the glass lives that long in the mean, for the other ways are open too. It is the time that belongs to the light. The measured time is always shorter: $\tau = \Phi_\mathrm{f}\,\tau_\mathrm{n}$.

## Five molecules {#sec:jab-five-molecules}

The table has five substances that glow. Everything up to the lifetime is measured. The last two columns are computed from the yield and the lifetime.

| Molecule | Takes most at, gives most at, nm | $\varepsilon$, L/(mol cm) | $\Phi_\mathrm{f}$ | $\tau$, ns | $k_\mathrm{f}$, s⁻¹ | $k_\mathrm{nr}$, s⁻¹ |
| --- | --- | --- | --- | --- | --- | --- |
| Quinine in acid | 347.5, 450 | not used here | 0.546 | 19.2 | 2.84 × 10⁷ | 2.36 × 10⁷ |
| EGFP | 488, 507 | 55,900 | 0.60 | 2.6 | 2.3 × 10⁸ | 1.5 × 10⁸ |
| mTurquoise2 | 434, 474 | 30,000 | 0.93 | 4.0 | 2.3 × 10⁸ | 1.8 × 10⁷ |
| mVenus | 515, 527 | 104,000 | 0.64 | 2.7 | 2.4 × 10⁸ | 1.3 × 10⁸ |
| [Ru(bpy)₃]²⁺ in water | 452, 620 | 14,600 | 0.028 | 650 | 4.3 × 10⁴ | 1.5 × 10⁶ |

(Quinine is from the report on a standard [@velapoldi1980], the three proteins are from an open data base of glowing proteins [@fpbaseegfp2026; @fpbasemturquoise2026; @fpbasemvenus2026], and the complex of ruthenium is from [@wikipediarubpy2026]. The proteins and the complex have no wavelength for their yield there.)

EGFP, mTurquoise2 and mVenus are proteins. Their ancestors come from a jellyfish, and biologists hang them on other proteins to see where these go in a cell. The last one is a metal ion with three flat organic molecules around it.

::: example ex:jab-two-proteins (Which of two proteins is quicker to shine?)
*The question.* mTurquoise2 has a yield of 0.93 and EGFP has 0.60. Does mTurquoise2 shine faster?

*Guess first.* It gives more light, so one would say yes.

*Work.* Use @eq:jab-natural twice: $0.93/(4.0\ \mathrm{ns}) = 2.3 \times 10^{8}\ \mathrm{s^{-1}}$ and $0.60/(2.6\ \mathrm{ns}) = 2.3 \times 10^{8}\ \mathrm{s^{-1}}$. They are *equally* fast. Now the dark side: $0.07/(4.0\ \mathrm{ns}) = 1.8 \times 10^{7}$ and $0.40/(2.6\ \mathrm{ns}) = 1.5 \times 10^{8}\ \mathrm{s^{-1}}$.

*Look back.* mTurquoise2 does not shine better. It *loses* about nine times less. A chemist who wants a brighter protein learns from this where to work: not at the light, but at the hole in the bucket. (The 9 is rough. The dark share 0.07 has only one digit, and if it were 0.08, the factor would be 8.)
:::

::: figure fig:jab-same-speed {fig=p9-02-same-speed-other-loss width=1}
The two proteins side by side, from the numbers of the table. The bars for the light are equal. The bars for the loss are not.
:::

::: example ex:jab-ruthenium (A slow red light)
*The question.* The complex of ruthenium glows for 650 ns, 250 times longer than EGFP. Is it a strong lamp?

*Work.* $k_\mathrm{f} = 0.028/(650 \times 10^{-9}\ \mathrm{s}) = 4.3 \times 10^{4}\ \mathrm{s^{-1}}$. That is about 5000 times slower than EGFP. The loss is $0.972/(650 \times 10^{-9}\ \mathrm{s}) = 1.5 \times 10^{6}\ \mathrm{s^{-1}}$, 35 times quicker than the light.

*Look back.* It is a weak lamp. It lives long because *both* ways are slow, and the light is the slower one. Its glow has to turn a spin, and Chapter 4 says what this costs. For chemistry the long life is a gift: in 650 ns an excited molecule meets many others, and Chapter 8 lives from that.
:::

## Bright and long are two things {#sec:jab-bright-and-long}

::: figure fig:jab-plane {fig=p9-02-table-b-as-a-plane width=1}
The five substances on a plane. To the right the light is quicker, and upward the loss is quicker. Both axes have powers of ten. On a slanted line the yield is the same.
:::

@fig:jab-plane is the best way to look at such a table. Go along a slanted line and the yield stays, but the lifetime changes by powers of ten. Go across the lines and the yield changes. Quinine lies close to EGFP in yield, with 0.55 and 0.60, and both its ways are about seven times slower.

::: misconception mis:jab-long-is-bright (A molecule with a longer lifetime glows more brightly)
*Why people think so.* For *one* substance it is often right. Take away a loss, and the lifetime and the yield grow together, $\Phi_\mathrm{f} = k_\mathrm{f}\,\tau$. The mistake is to compare two different substances.

*What is wrong* (@sec:jab-bright-and-long). The complex of ruthenium lives 160 times longer than mTurquoise2, and of a hundred excited molecules 3 give light, against 93.

*A test.* Ask for $k_\mathrm{f}$ too. Only when it is the same for both, the longer life means the higher yield. EGFP, mVenus and mTurquoise2 are such a case.
:::

One thing must be true before you use @eq:jab-natural, and it is easy to forget. Each photon that was taken must have brought its molecule to the state that glows. If half the molecules leave from S₂ in another way, the yield is halved, but the lifetime of S₁ does not notice it. Then $\Phi_\mathrm{f}/\tau$ is too small.

There is a second trap. A yield and a lifetime often come from two different papers, with two different solutions. Then you divide a number about one glass by a number about another. The row of ruthenium may be such a case. Its yield belongs to water with air in it, and the page does not say whether air was in the water when the lifetime was measured. Quinine is a case too. The report has its yield for sulfuric acid of 0.5 mol/L, and one of its tables has the lifetime for an acid ten times weaker. Here it does little harm. Another table of the same report has both numbers for one acid with 1 mol/L of H⁺, 0.55 and 20.2 ns, and the two rate constants become smaller by only about a twentieth [@velapoldi1980]. In the section after the next you will see two lifetimes of quinine that do not fit together at all.

::: check chk:jab-which-dye
@fig:jab-check-dyes has two dyes, A and B, with their bars for light and for loss.

1. Which one has the higher yield?
2. Which one is quicker to shine?
3. Which one lives longer?
:::

::: figure fig:jab-check-dyes {fig=p9-02-check-which-dye width=0.95}
For @chk:jab-which-dye. Two invented dyes. The rate constants stand on the axis.
:::
