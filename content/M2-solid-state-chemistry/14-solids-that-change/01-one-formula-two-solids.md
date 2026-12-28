---
title: One formula, two solids
---

Start with a question for the desk. Somebody gives you two crystals and says: "Both are $\ce{SiO2}$, pure." Are they the same substance?

## What a formula does not say {#sec:flp-two-solids}

You know one case. Graphite and diamond are both carbon, and one of them writes while the other one cuts glass. Sulfur has two crystals too, one for the room and one for above 95.5 °C (@ex:ice-sulfur). The fat in chocolate has six (@def:snp-fat-polymorph).

A formula counts atoms. It does not say where they are. In a molecule we have a word for this, *isomers*. In a solid the pattern has no end, and there is another word.

::: definition def:flp-polymorph (Polymorph) {concept=polymorph lean="none: a definition of a word, with nothing to prove"}
Two crystals with the same formula and a different pattern of the atoms are **polymorphs** of this substance.
:::

The Greek word means "many shapes", but it is the pattern that counts and not the shape. A long and a flat crystal of the same quartz are no polymorphs. They have the same cell. How do you find out? You take a powder pattern (@def:pdr-powder-pattern). Polymorphs have different distances between their planes, so they give different lines, even when a balance and a flame see no difference.

What must be equal? The substance itself. Melt both, and you have the same liquid. Dissolve both, and you have the same solution. All that differs belongs to the crystal: density, hardness, colour, the way it splits, the speed with which it dissolves. (This last point is a serious one for tablets, and volume D6 will come to it.)

Two near neighbours do *not* belong here. Glass has the formula of quartz, but it has no pattern that repeats. And a crystal that holds water in its cell has another formula.

::: figure fig:flp-two-lives {fig=m2-14-solids-with-two-lives width=1}
Five solids on one scale of temperature. The colour changes where the form changes. A bar ends where the solid melts or where another solid takes over. Temperatures from [@wikipediabariumtitanate2026; @wikipediatinpest2026; @robie1995; @wikipediaquartzinversion2026; @wikipediazirconia2026].
:::

::: check chk:flp-same-or-not
Are these pairs polymorphs? Give a reason.

1. White tin and grey tin.
2. Ice and water.
3. Rock salt as a cube and rock salt as a grain without faces.
4. $\ce{FeO}$ and $\ce{Fe2O3}$.
5. Quartz glass and quartz.
:::

## Who wins {#sec:flp-who-wins}

Two forms, one temperature. Which one is there in the end? The one with the lower molar Gibbs energy. This is the rule of Chapter 9 of volume P3, and nothing in it needs a liquid.

Look at the left picture of @fig:flp-gibbs. Both lines fall when it gets warmer, because $G_\mathrm{m}$ falls with the slope $-S_\mathrm{m}$. Of two forms, one has the larger entropy, so its line is steeper. In most cases it is the more open, looser one, where the atoms have more freedom to swing. In the cold it lies higher, because it is held together less firmly. In the heat it overtakes.

::: figure fig:flp-gibbs {fig=m2-14-gibbs-lines-that-cross width=1}
Left, two forms of any solid, a sketch. The full line is the form that wins. Right, the same for zirconia, $\ce{ZrO2}$, in numbers: how far the hot form lies above the cold one. Computed from the heat and the temperature in [@robie1995], both taken as constant.
:::

Where do they cross? Both Gibbs energies are equal there, so $\Delta H - T_0\,\Delta S = 0$ and

$$ T_0 = \frac{\Delta H}{\Delta S}. $$ {#eq:flp-crossing}

Take zirconia, a white ceramic that you will meet again at the end of this chapter. Its change into the hot form needs $\Delta H = 8.08$ kJ/mol and happens at 1478 K, that is 1205 °C [@robie1995]. So the entropy grows by $8080/1478 = 5.47$ J/(mol K). At room temperature the hot form then lies $8.08 - 298 \times 0.00547 = 6.45$ kJ/mol too high. It has no business there. Keep this in mind, because there *are* knife blades and crowns for teeth of it.

(An encyclopedia has 1170 °C for the same change [@wikipediazirconia2026]. This is not a slip of the pen. Such a change can come late on the way up and late on the way down, so two careful people can find two numbers. We come back to this waiting in @sec:flp-speed.)

## What pressure does {#sec:flp-pressure}

Squeeze both forms. Each Gibbs energy rises, and the one with the larger volume rises more. So *pressure helps the denser form*. By how much does the crossing move? You have the equation already (@eq:ice-clapeyron-s). Turned over, it says

$$ \frac{\mathrm{d}T_0}{\mathrm{d}p} = \frac{\Delta V}{\Delta S} = \frac{T_0\,\Delta V}{\Delta H}. $$ {#eq:flp-clapeyron}

Read the signs before you put in numbers. Going up over $T_0$, the entropy always grows, $\Delta S > 0$. So the sign of $\Delta V$ decides. If the hot form needs more room, pressure moves the change *up*. If the hot form is the smaller one, pressure moves it *down*.

Quartz is of the first kind. Its hot form needs more room, and the change comes at a higher temperature when quartz lies under pressure deep in the ground. Zirconia is of the second kind. Its hot form is denser. And tin? White tin is the hot form, and white tin is the denser one. Pressure moves its change down, so pressure *protects* white tin from the cold.

::: example ex:flp-tin-pressure (Squeeze a piece of tin)
*Grey tin becomes white at 286 K. The molar volume falls by 4.29 cm³, and the entropy grows by 7.41 J/(mol K) [@wagman1968]. How far does 1 bar move the change, and how far 1000 bar?*

*Sort the signs.* From grey to white $\Delta V$ is negative and $\Delta S$ is positive. So the slope is negative.

*One bar.* This is $10^5$ Pa.
$$ \Delta T_0 = \frac{\qty{-4.29e-6}{m^3/mol}}{\qty{7.41}{J/(mol K)}} \times \qty{1e5}{Pa} = \qty{-0.058}{K}. $$

*A thousand bar.* If both numbers stay constant, it is a thousand times as much, −58 K.

*Back.* The units: J is Pa m³, so m³ × Pa / (J/K) gives K. And the size? The weather moves the change by a few thousandths of a degree. A press moves it from a cool spring day to a cold winter night. A box of tin on a shelf feels nothing of this.
:::

The volumes come from the cells, and you will do this sum in @sec:flp-more-room.

## Who only waits {#sec:flp-who-waits}

Above the lower line in @fig:flp-gibbs runs a dashed one. Nobody forbids a solid to be there. It is only not the end of the way. Such a form is *metastable*. Diamond is one. At room pressure and room temperature it lies 2.90 kJ/mol above graphite (@ex:ice-diamond), and some diamonds have waited for more than a billion years [@wikipediadiamond2026].

Silica shows how common this is. Quartz has at least three relatives with the same formula, and all three lie in museums at room temperature:

| Form of $\ce{SiO2}$ | Molar volume in cm³ | Found in |
| --- | ---: | --- |
| coesite | 20.64 | craters, and stones that were deep in the Earth [@wikipediacoesite2026] |
| quartz | 22.69 | sand, granite, a watch |
| cristobalite | 25.74 | some volcanic stones, as white spots in dark volcanic glass [@wikipediacristobalite2026] |
| tridymite | 26.53 | hollows in some volcanic stones [@wikipediatridymite2026] |

The volumes are for 298 K [@robie1995]. Only quartz is at home at room temperature. The others were made where they *were* at home, and then the world around them got cold, or the pressure went away. Read the volumes, and you can say which is which. The dense one comes from pressure. The two open ones come from heat.

So a form that waits tells a story about its past. When people find coesite in a stone near the surface, they know that something pressed this stone hard once.

::: check chk:flp-who-wins
::: figure fig:flp-check-wins {fig=m2-14-check-who-wins width=1}
Three forms of a made-up solid.
:::

1. Which form in @fig:flp-check-wins wins at 200 K, and which one at 500 K?
2. Which form has the largest entropy? How do you see it?
3. C is never the lowest. Can you nevertheless have a piece of it?
4. B needs more room than A. What does pressure do to the crossing at 300 K?
:::
