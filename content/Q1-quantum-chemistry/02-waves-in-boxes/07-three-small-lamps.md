---
title: Three small lamps
---

**Not yet tested by a person.** We planned this lab on paper and with a program. No person has done it for the book yet, and every voltage that we print here is computed.

## The question

A dye takes one photon and lifts one electron. A small lamp of the kind that is called LED does the opposite. An electron falls down a step inside it, and one photon comes out. The battery has to lift the electron first. So the voltage of the lamp should tell how large its photons are. Is the step of a blue lamp larger than the step of a red one, and by how much?

Write your prediction before you start: the red lamp needs about ______ volts, the blue one about ______ volts, because ______.

::: lab lab:box-three-leds (The size of a photon) {kind=home kit=light,electric adult=true materials="led 3 piece, resistor 5 pieces, battery-1-5-v 2 pieces, multimeter 1 piece"}

You light three small lamps, one after the other, and you read a voltage. Take an hour for it. If you are under 14, an adult is beside you all the time.

::: safety {ghs=none}

Read this box to its end before the first step. No chemical is used here, so there is no pictogram. The dangers are light near an eye, a warm battery, and small parts. You need no safety glasses, because nothing here can splash or fly.

- **Only ordinary small LEDs,** one red, one green, one blue, as in the front of a radio. The last part of the lab has a fourth one, a small white LED of the same kind. Never an ultraviolet LED, never one of high power, never one out of a lamp or a torch, and never a laser.
- **Do not look into an LED from near.** Each lamp lies on the table and points at a sheet of white paper. You look at the light on the paper. This holds most of all for the blue one.
- **The resistor first.** At least one resistor of 100 ohm is always in the circuit. An LED never touches the batteries without it.
- **Two batteries of 1.5 V in a holder, and no other source.** No 9 V battery, no button cell, no charger and no socket in the wall.
- **Never join one end of a battery to its other end** with a wire. The wire and the battery get hot. If something gets warm or smells, take the batteries out of the holder.
- **The meter stays on volts.** Its plugs are in the sockets for volts, and you never turn it to amperes in this lab. On amperes it is like a bare wire.
- **Small parts.** Nobody under six is in the room. Count the parts before and after: three LEDs (four with the white one), five resistors, two batteries. When somebody has swallowed one of them, call the emergency number at once.
- **Afterwards:** take the batteries out of the holder. Keep the parts for the next lab where small children cannot reach them. Throw nothing of this lab into the waste bin: old batteries and old LEDs go to the collection for them.
- **If something goes wrong:** if an eye still sees spots after some minutes, a doctor must look at it. Write the emergency number of your country here before you start: ______

:::

**On the table.**

- A red, a green and a blue LED. Write down the wavelength from the packet or from the page of the shop. The usual ones are near 630, 525 and 465 nm.
- For the last part of the lab, if you do it: a small white LED of the same kind.
- Five resistors of 100 ohm.
- A holder with two batteries of 1.5 V, and wires with clips.
- A multimeter on its range for direct voltage up to 20 V.
- White paper, tape, a pencil and squared paper.

**The circuit.** @fig:box-lab-led-circuit shows it.

1. Leave the batteries out for now. Clip the five resistors together in a row, one after the other.
2. Join one end of the row to the plus wire of the holder. Join the other end to the long leg of the red LED. Join the short leg to the minus wire.
3. Tape the LED on the table, so that it points at the white paper.
4. Put the batteries into the holder. A red spot is on the paper. If it stays dark, take the batteries out and turn the LED round.

::: figure fig:box-lab-led-circuit {fig=q1-02-lab-led-circuit width=0.97}
Two batteries, one to five resistors in a row, and one LED. The meter touches the two legs of the LED and measures the voltage between them.
:::

**The readings.**

5. Hold the two tips of the meter on the two legs of the LED. Read the voltage $U_5$ to 0.01 V.
6. Hold the tips on the two ends of the row of resistors. Read this voltage, too.
7. Take the batteries out. Take one resistor out of the row. Put the batteries in again and read both voltages.
8. Go on with three, two and one resistor. Never go on to zero.
9. Do the same with the green LED, and then with the blue one.

| Resistors | Red: LED, V | Red: row, V | Green: LED, V | Green: row, V | Blue: LED, V | Blue: row, V |
| ---: | --- | --- | --- | --- | --- | --- |
| 5 | | | | | | |
| 4 | | | | | | |
| 3 | | | | | | |
| 2 | | | | | | |
| 1 | | | | | | |

:::

## From volts to photons

**The current.** You did not need a meter for it. It is the voltage on the row divided by the resistance of the row. With five resistors and 1.14 V on the row it is $1.14/500 = 2.3$ mA.

**The curves.** Draw the current against the voltage of the LED, one curve for each lamp, as in @fig:box-lab-led-curves. Each curve is steep. The current grows several times, and the voltage hardly moves. So the lamp has a voltage of its own. What is it?

**The photon.** An electron that goes through the voltage $U$ gets the energy $eU$. In electronvolts this is the same number as the volts. A photon has the energy $hc/\lambda$. For the red lamp
$$ \frac{\const{h}\,\const{c}}{\qty{630}{nm}} = \qty{1.97}{eV}, $$
and 2.36 eV for 525 nm and 2.67 eV for 465 nm.

::: figure fig:box-lab-led-curves {fig=q1-02-lab-led-curves width=0.9}
What we expect: current against voltage for three lamps. The marks are the five circuits of the lab with a source of 3.0 V. The dashed lines are the energies of the photons divided by $e$. Computed from a simple model, not measured.
:::

Put your voltage at the *smallest* current beside the photon. Our model gives these numbers for five resistors:

| Lamp | Photon, eV | Voltage, V | Difference |
| --- | ---: | ---: | ---: |
| red, 630 nm | 1.97 | 1.86 | 0.11 |
| green, 525 nm | 2.36 | 2.23 | 0.13 |
| blue, 465 nm | 2.67 | 2.51 | 0.16 |

The voltage is a little *smaller* than the photon. Does the lamp make energy from nothing? No. The electrons of a warm crystal do not all start at the same height. A few have more energy by chance, and these are the ones that get over the step at a low voltage. The warmth of the room pays the rest. This is also why the lamp has no sharp voltage at which it begins.

**A constant of nature on squared paper.** Draw the three voltages against the frequency of the light, $c/\lambda$: 476, 571 and 645 THz. Lay a line through the points. Its slope is $h/e$. From our three computed voltages it comes out as $3.85 \times 10^{-15}$ V s, and with the charge of the electron $h = 6.17 \times 10^{-34}$ J s. That is 7 % too low, although nobody made an error of reading. The three lamps had different currents. Your own number will be 10 to 20 % off, and it can go to either side. An error of 0.05 V in the red or the blue lamp already moves it by 7 to 8 %.

So this lab does not measure Planck's constant well. It answers a question of size. The photon of a blue lamp has nearly 3 eV, and the photon of a red one has 2. This is the size of the steps in our dyes, too.

## It did not work?

These are the causes that we expect, because no reader has sent a result yet.

- **No lamp shines.** The LED is the wrong way round, or a clip holds on air. Take the batteries out before you change something.
- **The blue lamp stays dark with five resistors.** Look in a dim room. If the two batteries together give less than 2.8 V, they are old.
- **The green lamp needs nearly as much as the blue one.** That happens. The crystal of many green lamps is made like that of blue ones, and it needs more than its photon says. Write it down as it is.
- **Your voltage is above the photon.** Some of the voltage is lost at contacts and in the crystal. It is the more, the larger the current is. Use the reading with five resistors.

## Change one thing

- Read all three lamps at the *same* current of 2 mA from your curves. Does the slope get better?
- Lay the red LED with its circuit for ten minutes in a cold place that is dry. Stay with it, and take the batteries out after it. Does its voltage go up or down? Ask first what the warmth paid.
- Use a small white LED of the same kind, never one out of a lamp or a torch. It needs its resistor, and it shines on the white paper, like the blue one. Its voltage is that of a blue one. What does this tell you about how it makes white light?
