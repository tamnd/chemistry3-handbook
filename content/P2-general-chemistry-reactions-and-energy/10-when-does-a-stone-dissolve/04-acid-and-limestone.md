---
title: Take the carbonate away
---

Drop a piece of shell from a boiled egg into a wide open glass of vinegar. Wear safety glasses, because the bubbles throw drops, and follow the safety box of @lab:sto-shell. The glass is never closed, because a gas comes out. In a minute the shell is covered with bubbles, and it gets thinner while you wait. A shell is nearly all limestone: about 95 parts in 100 are calcite, and the rest is mostly protein and water [@athanasiadou2018]. In plain water the same piece lies for weeks and you see nothing.

Vinegar has no calcium in it and no carbonate. The solubility product of calcite is the same in it as in water. So the acid did not change the law. What did it do?

## A leak on one side {#sec:sto-leak}

Follow a carbonate ion that has left the shell a moment ago. In water it swims about and sooner or later comes back to the stone. In vinegar it meets an oxonium ion first. Carbonate is a base, and Chapter 8 has told you what a base does with a proton: it takes it. Now it is hydrogencarbonate, $\ce{HCO3-}$. It takes a second proton and falls apart into carbon dioxide and water. The gas leaves the glass.

That carbonate ion never comes back. The calcium ion that left with it stands at the stone and waits for a partner, and there is none. Look at the product: the calcium is there, and the carbonate is nearly gone. $\Omega$ is far below 1. The stone sends out as many ions as before, but fewer come back. So it goes on dissolving, and the acid takes the new carbonate too. @fig:sto-carbonate-taken shows the leak.

::: figure fig:sto-carbonate-taken {fig=p2-10-carbonate-taken-away width=1}
A stone in water that holds acid. A carbonate ion leaves the crystal, takes a proton, and then a second one. What is left is a molecule of carbon dioxide, and it goes away as gas. The calcium ions stay in the water.
:::

::: reaction rxn:sto-acid (Limestone and acid)
$$
\ce{CaCO3(s) + 2H3O+(aq) -> Ca^2+(aq) + CO2(g) + 3H2O(l)}
$$
:::

::: example ex:sto-shell (How much vinegar for one gram of shell?)
One gram of shell has 0.95 g of calcite. With \qty{100.09}{g/mol} this is 9.5 mmol. Each unit needs two protons, so 19 mmol.

The vinegar of Chapter 2 had \qty{0.83}{mol/L} of ethanoic acid. So the least volume is $19/0.83 = 23$ mL. It is a weak acid, and at any moment nearly all its protons are still at home. But each proton that the carbonate takes is replaced by a new one, and so all of them count.

The gas is 9.5 mmol too, or 0.42 g. At 25 °C and 1 bar it fills 0.24 L, a whole glass from a piece of shell that fits on a spoon.
:::

## How much at which pH? {#sec:sto-ph}

A leak need not be complete. Suppose that something keeps the water at a fixed pH, and all the carbonate that dissolves stays in the water. How much stone goes in?

From $s$ moles of stone come $s$ moles of calcium. The other $s$ moles are shared by three forms: $\ce{CO3^2-}$, $\ce{HCO3-}$ and $\ce{CO2}$. Only the first one counts in the product. Let $\alpha$ be its share. Then $K_\mathrm{sp} = s \times \alpha s$, and
$$ s = \sqrt{\frac{K_\mathrm{sp}}{\alpha}}. $$ {#eq:sto-share}
At pH 12 nearly all of it is carbonate, $\alpha$ is close to 1, and you have the old formula back. At pH 7 only one in 2600 is carbonate, the root of 2600 is 51, and the stone dissolves 51 times better.

You get $\alpha$ from the two steps of Chapter 8. By @eq:pro-share, each form is the one before, times $K_\mathrm{a}/h$. So the three stand to each other as $1$ to $K_\mathrm{a1}/h$ to $K_\mathrm{a1} K_\mathrm{a2}/h^2$. The table has the result. In this chapter we take $\mathrm{p}K_\mathrm{a1} = 6.35$ and $\mathrm{p}K_\mathrm{a2} = 10.33$, from the same list as the solubility products [@ball1991]. Chapter 8 had 6.37 for the first, from another list. The difference moves the stone by less than 3 percent.

| pH | share of $\ce{CO3^2-}$ | calcite, in mg for each litre |
| --- | --- | --- |
| 12 | 0.98 | 5.8 |
| 11 | 0.82 | 6.3 |
| 10 | 0.32 | 10 |
| 9 | 0.045 | 27 |
| 8 | $4.5 \times 10^{-3}$ | 85 |
| 7 | $3.8 \times 10^{-4}$ | 290 |
| 6 | $1.4 \times 10^{-5}$ | 1500 |

We stop at 6. Below that the water would have to hold so much carbon dioxide that it comes out in bubbles, and then there is no end: the stone dissolves until it is gone or the acid is.

Not every stone cares. @fig:sto-against-ph has three of them. Magnesium hydroxide gives $\ce{OH-}$, the strongest base that lasts in water, and its curve is the steepest. The carbonate comes next. Silver chloride does not notice the acid at all. Why not? Chloride is the base of a strong acid. It does not take a proton, so there is no leak.

::: figure fig:sto-against-ph {fig=p2-10-solubility-against-ph width=1}
Three solids in water with a fixed pH. Computed at 25 °C for ions that ignore each other, with the constants of the U.S. Geological Survey [@ball1991].
:::

So you can tell from a formula what an acid will do. Ask what the negative ion is. If it is the base of a weak acid, as carbonate, hydroxide, fluoride or phosphate, acid helps the solid into the water. If it is the base of a strong one, as chloride, bromide or iodide, it does not.

::: example ex:sto-mgoh2 (Milk of magnesia)
The white milk in the bottle is water with solid magnesium hydroxide, $K_\mathrm{sp} = 6.9 \times 10^{-12}$, one to two. In pure water
$$ s = \sqrt[3]{\frac{\qty{6.9}{} \times 10^{-12}}{4}} = \qty{1.2}{} \times 10^{-4}, $$
which is 7 mg in a litre. The hydroxide is twice that, $2.4 \times 10^{-4}$. So the pOH is 3.62, and by @eq:pro-sum the pH is 10.38.

Now hold the water at pH 9. The hydroxide is fixed at $1.0 \times 10^{-5}$, and
$$ [\ce{Mg^2+}] = \frac{\qty{6.9}{} \times 10^{-12}}{(\qty{1.0}{} \times 10^{-5})^2} = \qty{0.069}{}. $$
Nearly six hundred times more. The acid of a stomach is far below pH 9, so there the milk clears up. And in the bottle it is a gentle base, because so little of it is dissolved at a time.
:::

## Water takes some, too {#sec:sto-pure}

One more look at pure water, because we made a mistake there. @sec:sto-map gave $s = \sqrt{3.3 \times 10^{-9}} = 5.8 \times 10^{-5}$ for calcite, about 6 mg in a litre. That counts each carbonate ion as it left the stone. But carbonate is a base, and water itself can give it a proton:
$$ \ce{CO3^2-(aq) + H2O(l) <=> HCO3-(aq) + OH-(aq)}. $$
Its constant is $K_\mathrm{w}/K_\mathrm{a2} = 10^{-14.00 + 10.33} = 2.1 \times 10^{-4}$, which is larger than the concentrations here. So most of the carbonate takes the offer.

Call the hydrogencarbonate $y$. Then there is as much hydroxide, and the carbonate that is left is $y^2/(2.1 \times 10^{-4})$. The calcium is the sum of the two. Try values of $y$ until calcium times carbonate is $3.3 \times 10^{-9}$. At $y = 8.0 \times 10^{-5}$ the carbonate is $3.0 \times 10^{-5}$, the calcium is $1.1 \times 10^{-4}$, and the product is right.

So 11 mg dissolve in a litre and not 6, and the water ends at pH 9.9 (@fig:sto-pure-water). A piece of limestone makes pure water about as basic as soap does.

::: figure fig:sto-pure-water {fig=p2-10-calcite-pure-water width=1}
A litre of pure water with calcite, and no air. Each square stands for a millionth of a mole. Of 110 carbonate ions that left the stone, 80 have taken a proton from water.
:::

"And no air" is a condition that no river and no kettle fulfils. Air has carbon dioxide in it, and carbon dioxide in water is an acid. What it does to a mountain comes next.

::: check chk:acid-and-limestone
1. Which of these dissolve better in acid than in water: $\ce{BaCO3}$, $\ce{AgBr}$, $\ce{CaF2}$, $\ce{Fe(OH)3}$?
2. Ten grams of shell go into 100 mL of the vinegar of @ex:sto-shell. Will all of it dissolve?
3. At pH 8 the share of carbonate is $4.5 \times 10^{-3}$. Compute $s$ for calcite from it, and compare with the table.
4. Why does the pH of a glass of vinegar rise while a shell dissolves in it?
:::
