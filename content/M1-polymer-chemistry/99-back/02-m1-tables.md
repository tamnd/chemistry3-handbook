---
title: Tables
---

These are the formulas and the numbers that come back in more than one chapter. Each formula has the condition under which it holds, and each number has its source.

## The formulas and when they hold {#sec:m1-table-formulas}

Read the last column first. The summaries of the chapters have more formulas than this table.

### One chain and a crowd

| Formula | Number | It holds when |
| ---------------------------------- | -------------- | ------------------------------ |
| $M = xM_0$ | @eq:gnt-mass | the two ends are small beside the chain |
| $M_\mathrm{n} = \sum N_iM_i/\sum N_i$ | @eq:avg-mn | always, as a definition: each chain counts once |
| $M_\mathrm{w} = \sum N_iM_i^2/\sum N_iM_i$ | @eq:avg-mw | always, as a definition: each gram counts once |
| $\text{Đ} = M_\mathrm{w}/M_\mathrm{n}$ | @eq:avg-dispersity | always; it is 1 only when all chains are alike |
| $\Pi = \rho RT/M_\mathrm{n}$ | @eq:avg-osmosis | endlessly thin solutions |
| $[\eta] = KM^a$ | @eq:gnt-power | one polymer in one solvent at one temperature, chains not too short |

### Chains by steps

| Formula | Number | It holds when |
| ---------------------------------- | -------------- | ------------------------------ |
| $X_\mathrm{n} = 1/(1-p)$ | @eq:stg-carothers | two ends on each molecule, equal numbers of both sorts, no rings |
| $X_\mathrm{n} = (1+s)/(1+s-2sp)$ | @eq:stg-balance | $p$ counts the scarce ends |
| $X_\mathrm{n} = 1 + \sqrt K$ | @eq:stg-closed-length | closed vessel, no water at the start |
| $w_x = x\,p^{x-1}(1-p)^2$ | @eq:flr-mass | one chance $p$ for all ends, no rings |
| $\text{Đ} = 1 + p$ | @eq:flr-dispersity | as above |
| $p_\mathrm{c} = 1/(f-1)$ | @eq:gel-critical | units with $f$ equal arms, no rings |

### Chains from one end

| Formula | Number | It holds when |
| ---------------------------------- | -------------- | ------------------------------ |
| $r = k_\mathrm{p}[\mathrm{M}]\sqrt{ek_\mathrm{d}[\mathrm{I}]/k_\mathrm{t}}$ | @eq:rdc-rate | steady state, chains end only in pairs |
| $X_\mathrm{n} = 2\nu/(1+\lambda)$ | @eq:rdc-pairs | long chains, no transfer |
| $1/X_\mathrm{n} = 1/X_{\mathrm{n},0} + C\,[\mathrm{T}]/[\mathrm{M}]$ | @eq:rdc-mayo | the conversion is small, and the new radical starts again soon |
| $T_\mathrm{c} = \Delta H/(\Delta S + R\ln([\mathrm{M}]/c_\mathrm{pure}))$ | @eq:cei-ceiling | long chains with living ends, and the concentration is named |
| $F_1 = (r_1f_1^2 + f_1f_2)/(r_1f_1^2 + 2f_1f_2 + r_2f_2^2)$ | @eq:cop-mayo-lewis | small conversion, only the last unit counts, no way back |
| $X_\mathrm{n} = ([\mathrm{M}]_0 - [\mathrm{M}])/[\mathrm{I}]_0$ | @eq:ctl-ratio | each starter begins one chain, and none dies |
| $\text{Đ} = 1 + 1/X_\mathrm{n}$ | @eq:ctl-width | as above, and all chains start at once |
| $mm = 1 - 3\sigma(1-\sigma)$ | @eq:tac-site | the site chooses the side, and each choice is free |
| $mm = P^2$ | @eq:tac-end | the last unit chooses, and each choice is free |

### The finished plastic

| Formula | Number | It holds when |
| ---------------------------------- | -------------- | ------------------------------ |
| $w_\mathrm{c} = \rho_\mathrm{c}(\rho-\rho_\mathrm{a})/[\rho(\rho_\mathrm{c}-\rho_\mathrm{a})]$ | @eq:hrd-share | crystal and tangle only, no air, no filler |
| $T_\mathrm{g} = T_\infty - K/M_\mathrm{n}$ | @eq:hrd-length | a model for one polymer, chains not too short |
| $M_\mathrm{n}' = M_\mathrm{n}/(1+q)$ | @eq:lif-cuts | $q$ cuts for each chain, no net and no mass lost; for every crowd |

## Plastics on a package {#sec:m1-table-codes}

| Code | Plastic | Repeat unit, g/mol | Density, g/cm³ |
| ------ | -------------------------------- | -------------------- | ------------------------------ |
| 1 | PET | 192.17 | 1.38 [@wikipediapolyester2026] |
| 2 | stiff polyethylene, HDPE | 28.05 | 0.96 [@phengsaart2022] |
| 3 | PVC | 62.50 | 1.4 [@wikipediapvc2026] |
| 4 | soft polyethylene, LDPE | 28.05 | 0.92 [@phengsaart2022] |
| 5 | polypropylene, PP | 42.08 | 0.90 [@phengsaart2022] |
| 6 | polystyrene, PS | 104.15 | 0.96 to 1.05 [@wikipediapolystyrene2026] |
| 7 | all others | | |

The masses are computed from the formulas. Four of the others: nylon 6,6 has 226.32 g/mol, nylon 6 has 113.16, a lactic acid unit of PLA 72.06, and acrylic glass 100.12. A code names the unit. It is no promise that somebody will recycle the thing (@sec:lif-code).

## How far the steps have gone {#sec:m1-table-steps}

Computed with @eq:stg-carothers and @eq:flr-mass-average. The masses leave out the ends.

| Conversion $p$ | $X_\mathrm{n}$ | $X_\mathrm{w}$ | $M_\mathrm{n}$ of nylon 6,6, g/mol | $M_\mathrm{n}$ of PET, g/mol |
| ---------------- | -------- | -------- | -------------------- | -------------------- |
| 0.90 | 10 | 19 | 1132 | 961 |
| 0.95 | 20 | 39 | 2263 | 1922 |
| 0.98 | 50 | 99 | 5658 | 4804 |
| 0.99 | 100 | 199 | 11,316 | 9608 |
| 0.995 | 200 | 399 | 22,632 | 19,217 |

## One bottle of polyethylene {#sec:m1-table-srm}

SRM 1475 is the sample that Chapters 2, 3, 5, 13 and 14 mean when they say "a real polyethylene". The numbers are from its certificate [@nbs1475].

| Mean | g/mol | From |
| ------------------------------ | ---------------------- | ---------------------- |
| $M_\mathrm{w}$ | 52,000 ± 2000 | scattered light |
| $M_\mathrm{n}$ | 18,310 ± 360 | the column of @sec:avg-large-ones-first |
| $M_\mathrm{w}$ | 53,070 ± 620 | the same |
| $M_z$ | 138,000 ± 3700 | the same |

What stands after the sign ± is the standard deviation of the mean.

## Radicals at 60 °C {#sec:m1-table-radicals}

From one paper [@alghamdi2024]. The solution had 0.67 mol/L of the monomer. The two constants are in L/(mol s). The length was computed in the paper, not measured.

| Monomer | $k_\mathrm{p}$ | $k_\mathrm{t}$ | Mean length |
| ------------------------------ | ---------- | ---------------------- | ------------ |
| styrene | 341 | $3.95 \times 10^{8}$ | 18 |
| methyl methacrylate | 834 | $9.64 \times 10^{7}$ | 59 |
| dodecyl methacrylate | 1281 | $1.98 \times 10^{7}$ | 199 |

For styrene as a pure liquid of 8.7 mol/L the growth has $\Delta H = -70$ kJ/mol and $\Delta S = -104$ J/(mol K). Compare a value from another table only when you know its concentration (@sec:cei-more-room).

## Seven ceilings {#sec:m1-table-ceilings}

For the pure monomers, from an encyclopedia that follows a textbook [@wikipediaceiling2026].

| Monomer | Ceiling, °C | Monomer | Ceiling, °C |
| ------------------------------ | ------------ | ------------------------------ | ------------ |
| α-methylstyrene | 66 | isoprene | 466 |
| isobutene | 175 | butadiene | 585 |
| methyl methacrylate | 198 | ethene | 610 |
| styrene | 395 | | |

Many chains break in other ways long before their ceiling (@sec:cei-what-comes-back).

## Four pairs of monomers {#sec:m1-table-ratios}

| Monomer 1 | Monomer 2 | $r_1$ | $r_2$ | Source |
| ---------------------------- | ---------------------------- | ---------- | ---------- | ------------------------ |
| styrene | methyl methacrylate | 0.44 | 0.44 | 80 °C [@wakiuchi2026] |
| pentafluorostyrene | methyl methacrylate | 3.50 | 0.20 | [@peltekoff2020] |
| methyl methacrylate | dibutyl itaconate | 3.53 | 0.38 | 70 °C [@gupta2025] |
| maleic anhydride | styrene | 0.01 | 0.02 | [@wikipediamayolewis2026] |

The second pair does not go well through the points of its own paper, and Chapter 9 asks why (@sec:cop-are-they-different). The two temperatures of ten plastics are in @sec:m1-map-of-the-plastics.

## Thirty-nine wrong ideas {#sec:m1-table-wrong}

Each line says something that sounds right. If you nod at one, read the box.

| It sounds right | What speaks against it |
| ---------------------------------------------- | -------------------- |
| Plastic is one substance | @mis:btl-one-plastic |
| The triangle is a promise | @mis:btl-triangle-promise |
| A polymer is a pile of small molecules | @mis:btl-pile |
| The chains were seen first and measured later | @mis:gnt-seen-first |
| A polymer is a pile of monomers | @mis:gnt-pile |
| Large molecules have large effects | @mis:gnt-large-effect |
| All chains in a sample have the same length | @mis:avg-all-the-same |
| The average is the most common length | @mis:avg-average-is-common |
| A larger sample has a larger molar mass | @mis:avg-larger-sample |
| A chain eats one monomer after another | @mis:stg-one-after-another |
| 95 percent is nearly done | @mis:stg-95-is-good |
| The water is only a side product | @mis:stg-water-is-a-side-matter |
| Most chains have about the mean length | @mis:flr-most-are-average |
| When it is chance, nothing can be foretold | @mis:flr-chance-means-anything |
| The net comes when all ends have reacted | @mis:gel-all-ends-first |
| A gel is a thick liquid | @mis:gel-thick-liquid |
| All chains grow slowly together | @mis:rdc-all-together |
| More starter, longer chains | @mis:rdc-more-starter |
| The starter is a catalyst | @mis:rdc-starter-as-catalyst |
| Heat breaks the strong bonds, and this is all | @mis:cei-heat-breaks-the-strongest |
| Above the ceiling a plastic falls apart at once | @mis:cei-above-means-falls-apart |
| Growth makes order, so it should not happen | @mis:cei-order-is-forbidden |
| What goes in comes out | @mis:cop-mixture-is-chain |
| A copolymer is a mixture of two plastics | @mis:cop-copolymer-is-blend |
| Living means lively | @mis:ctl-living-is-alive |
| A controlled growth has no dead chains | @mis:ctl-no-dead-chains |
| Better control is faster | @mis:ctl-control-is-faster |
| Turn it until it fits | @mis:tac-turn-it-straight |
| Atactic means impure | @mis:tac-atactic-is-impure |
| The metal walks along the chain | @mis:tac-pulls-along |
| A ring of six has no strain and never opens | @mis:rop-six-never-opens |
| The rings hang in the chain like beads | @mis:rop-ring-in-the-chain |
| Compostable means that it goes away anywhere | @mis:rop-compostable |
| A plastic melts at one temperature, like ice | @mis:hrd-one-melting-point |
| Hard plastics have stronger bonds | @mis:hrd-strong-bonds |
| Glass is what windows are made of | @mis:hrd-only-window-glass |
| What has crumbled is gone | @mis:lif-powder-is-gone |
| Recycled means as good as new | @mis:lif-recycled-is-new |
| The triangle says that it will be recycled | @mis:lif-triangle |
