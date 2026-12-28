---
title: Data lab, judge the judges
---

A test can be judged only against a truth you already hold. For harm there is no such public truth to hand a class, and this book keeps no table of poisons. So we judge the judges on a different property, one that is public, measured the same way for every substance, and squarely a green-chemistry question: does a molecule break down? A flask test asks whether microbes take a substance apart within 28 days. "Ready" means they did; "not ready" means they did not in the flask, which is not the same as "never". The question is degradation, not poison, and everything you learn about finds, clears and the worth of a yes carries straight back to a test for harm.

**Not yet tested by a person.** This lab needs paper and a pencil. A program has done the counts, and no class has tried it.

::: lab lab:dlt-judge-the-judges (A rule, a second rule, and both in a row) {kind=data data=T3/ready-in-28-days}
**Question.** Can a short rule, read off a formula, tell which substances break down? And does a rule that scores well on the substances you built it from still score well on substances it has never seen?

**The data.** A public set of 1055 substances, each with a few counts from its formula and the result of the ready-biodegradability test [@mansouri2013; @ucibiodeg2013]. We kept seven of the counts and the class, and nothing that names the substance; the files are in `data/T3/ready-in-28-days`. Of the 1055, 356 are ready, about 34 in 100. The set comes in two parts: 837 to build on (*train*) and 218 held back (*test*).

Five signs in the formula lean for or against breaking down. For each, here is how many substances carry it, the share of those that are ready, and the share of the rest that are ready.

| Sign in the formula | Have it | Ready with it | Ready without it |
| --------------------------------------- | ----: | ----: | ----: |
| a halogen atom | 232 | 6.0 | 41.6 |
| a carbon with four carbon neighbours | 149 | 6.7 | 38.2 |
| a nitro group on a ring | 63 | 3.2 | 35.7 |
| an ester on a benzene ring | 30 | 73.3 | 32.6 |
| no ring at all | 357 | 54.1 | 23.4 |

The shares are counted over all 1055 and rounded to one place. The four fields and the worth of a yes are as in @sec:dlt-worth; here a *yes* means "will break down".

**Do this.**

1. For each of the five signs, say from its two shares whether it points toward *ready* or away from it, and by how much.
2. Build *Rule 1* from the first three signs and two more counts, the oxygens and the rings: say *ready* when a substance has none of a halogen, a four-carbon carbon or a ring-nitro, has at least one oxygen, and no more than one ring. Run it over all 1055, fill the four fields, and find how many it says yes to, how many of those are right, and its finds and clears.
3. Build two one-sign judges: *A* says ready if there is any oxygen; *B* says ready if there is no halogen. Find the finds and clears of each. Then run *both in a row*: keep *ready* only when A and B agree. What happens to finds, and what happens to clears?
4. Now the honesty test. Run Rule 1 on the 837 training substances by themselves, then on the 218 held-back ones. Compare its share right on the two. How much worse is it on the substances that were held back?
:::

## What to expect {#sec:dlt-lab-judges}

Cover this part until your sheets are full.

**The signs.** The first three signs point hard *away* from breaking down: a halogen, a four-carbon carbon or a nitro on a ring, and the share that is ready falls from about a third or more to under seven in a hundred. Halogens and crowded carbons give microbes little to grab. The last two point the other way: with an ester on the ring, or with no ring at all, the share ready climbs. A sign is never a verdict; it only shifts the odds, exactly as a structural alert does for harm.

**Rule 1.** Over all 1055 it says *ready* to 387 substances and is right about 263 of them. It finds about 74 in 100 of the ready ones and clears about 82 in 100 of the rest, for about 79 right answers in 100. Set that against the lazy judge who says "not ready" to everything: that one is right 66 in 100, because two-thirds truly are not ready. The rule is better, but a reader who hears only "right four times in five" has not heard that saying nothing clever already gets two in three.

**Both in a row.** Judge A, the oxygen judge, finds almost all the ready ones (about 85 in 100) but clears few (about 37), because so many substances have an oxygen somewhere. Judge B, the no-halogen judge, finds even more (about 96) and clears fewer still (about 31). Run them in a row, keeping *ready* only when both agree, and finds slips to about 83 while clears climbs to about 55. Demanding two yeses is stricter: you are surer of the ones you keep and you throw more of the good ones away. It is the two-in-a-row of @fig:dlt-two-in-a-row, read from the other side.

**The honesty test.** On the 837 substances of the first part, Rule 1 is right about 80 in 100. On the 218 held back, about 75. Do not lean hard on those five points: in a set of only 218, chance by itself moves the share by about three points up or down. Our test was not a strict one either, because the table of signs above was counted over all 1055, the held-back ones too. Still, the drop goes the way one should expect. It points to a trap that grows with every knob a rule is allowed to turn to fit its examples. A judge scored only on the molecules it was built from always flatters itself. The number that matters is the one it earns on molecules it has never met, and the honest way to get that number is to hold some back, and not to look at them while you build.

A last word on why this set and not a set of poisons. The ready-biodegradability test is run the same way worldwide, its results are public, and "not ready" shames no molecule the way "toxic" would. We can hand you the whole table and let you be the judge. For harm there is no such table in this book, on purpose, and the reasons are the subject of the next page.
