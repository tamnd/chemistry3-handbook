# Experiments

Chemistry is learned with the hands and the eyes. A reader of Chemistry 3.0 does something from the first volume: with water, salt and vinegar at school age, with red cabbage and a phone camera from middle school, with careful measurement in the kitchen at university, and with real spectra, structures and rates from the open databases at every level from high school. This file sets the kinds of experiment, the materials, the analysis and the rules of safety. 52-hazard-policy.md has the rules that no volume may break.

## Five kinds of experiment

| Kind | What it is | Where |
| --- | --- | --- |
| Activity | A short thing to do and see, with no numbers or with counting | Elementary volumes, on most page spreads |
| Home lab | A measurement at home with kitchen and pharmacy materials, with an analysis | Middle school to undergraduate |
| Supervised lab | An experiment for a school or university laboratory with a teacher. The text gives what it shows, the idea of the method, the hazards and a set of real results to analyse. The working instructions come from the laboratory | High school and undergraduate |
| Data lab | An analysis of published data: a table of rates, a spectrum, a crystal structure, a record of the air | High school to research |
| Reproduction | A published result found again from open data and open code | Graduate and research |

A reader who has only a kitchen and a laptop can finish every volume: each supervised lab comes with its data.

## The kits

Each volume lists its kit in the front matter, with an approximate price. A lab never needs a thing that is not in the kit of its volume or a lower one.

| Kit | Level | Contents | Approximate cost |
| --- | --- | --- | --- |
| Kitchen | elementary and up | Water, sparkling water, ice, salt, sugar, vinegar, baking soda, oil, starch, red cabbage, yeast, milk, eggs, steel wool, coffee filters, clear cups, a kitchen scale, spoons | what the kitchen has |
| Pharmacy | middle and up | Vitamin C tablets, 3 percent hydrogen peroxide, iodine tincture (drops only), citric acid, washing soda, Epsom salt, calcium lactate (E327), rubbing alcohol (small amounts, no flame near), food colours, gloves, safety glasses | about 15 US dollars |
| Measuring | middle and up | A pocket scale to 0.01 g, a thermometer, plastic syringes of 1 and 10 mL without needles, pH paper, a stopwatch, a phone with a camera | about 25 US dollars |
| Light | high and up | A phone colorimeter from card, white LEDs, food colours for calibration, a piece of diffraction grating film | about 10 US dollars |
| Electric | high and up | 1.5 V and 9 V batteries, wires with clips, resistors of 100 ohm and 1000 ohm, pencil leads, copper and zinc strips, a multimeter | about 20 US dollars |
| Models | middle and up | Clay and toothpicks, or a set of molecular models; paper templates printed from the site | 0 to 25 US dollars |

Safety glasses are in every kit from middle school on. The first lab of each volume has the reader put them on.

## Examples by level

| Volume | Lab | What the reader finds |
| --- | --- | --- |
| S1 | Which cloth keeps teddy dry? Count spoons of cold water until the first drip, with the same spoon and the same size of cloth | A fair test: only the cloth is different, and a picture graph shows the best raincoat |
| S2 | The trial of the can: one closed can from the refrigerator and one from the cupboard, wiped with white paper after a quarter of an hour | The drops on a cold can come from the air and not through the wall |
| S6 | Three ways to keep an apple slice from turning brown | A fair test with one change at a time |
| S9 | Weigh two cups, Epsom salt in water and washing soda in water, before and after they are mixed; then do the same with baking soda and vinegar in an open cup | A white solid appears and the mass stays the same; in the second one the gas leaves and takes its mass with it |
| S10 | A pH scale from red cabbage | Order twelve kitchen things from acid to base |
| S15 | Baking soda and vinegar in an open cup on a pocket scale, with the loss of mass foretold first | 5.0 g of baking soda gives about 2.6 g of gas, as the equation says |
| S16 | How much gas from one tablet? | The mole as a count that a kitchen scale can make |
| S19 | A pencil-lead cell and a stack of coins | A voltage from two metals and a wet paper |
| P2 | The vitamin C iodine clock | The rate law, the order and an activation energy from a stopwatch |
| P3 | A coffee-cup calorimeter for a cold pack | An enthalpy of solution within 10 percent |
| A1 | Vitamin C in juice by titration with iodine drops | A concentration with an uncertainty that the reader can defend |
| F3 | Weigh the same coin forty times | What a standard deviation looks like |
| A3 | A spectrometer from a box, a film and a phone | A wavelength with an error, the noise of the phone and the smallest amount |
| M1 | Pieces of shop plastic in tap water and in salt water | Plastic is not one substance, and a density lies between two limits |

The numbers in the last column are goals for the test readers, and the text prints what they got.

## Data labs

Each data set has a fetch script, checksums, a licence and a citation in `data/<code>/` (44-numbers-and-data.md).

| Volume | Data | Source |
| --- | --- | --- |
| P2, P4 | Rates of historic and modern reactions, with temperature | The original papers, typed by two people and compared |
| P3 | Vapour pressures, heat capacities, enthalpies | NIST Chemistry WebBook and other tables, within their terms |
| P5 | Infrared bands of gases, iodine vapour, Raman lines, heat light of the Earth, constants of small molecules | Infrared library of the US EPA (1992), MPI-Mainz atlas, Rasetti (1929), PREFIRE mission, NIST Chemistry WebBook, within their terms |
| A2 | ¹H and ¹³C NMR, infrared and mass spectra of unknowns | NMRShiftDB, MassBank |
| A6, M2 | Crystal structures | Crystallography Open Database |
| B1, B9 | Protein structures | Protein Data Bank, AlphaFold Database |
| E2, E5 | Carbon dioxide, methane, ozone and particles in air | Scripps, NOAA, NASA, one public network for a street |
| E8 | Carbon in the sea | GLODAP |
| Q3, Q9 | Energies of small molecules | QM9, published benchmark sets |
| T4, T20 | Production of ammonia, plastics, cement and steel | USGS and other public statistics |

A data lab says what the data are, how somebody measured them, what the reader computes, and what the accepted value is.

## The page of an experiment

Each lab has the same page plan, so that a reader knows where to look:

1. A picture of everything on the table before the start, with labels.
2. The question, and a line for the reader's prediction.
3. The safety box with the pictograms, what to wear, where to work, what to do with a spill, and how to throw things away.
4. The steps, one action each, each with a drawing up to high school.
5. A table to fill in, and a photograph of a real run.
6. "What you see, what the particles do, what the symbols say."
7. The analysis at the level of the volume.
8. "It did not work?": the three most frequent causes, from the test readers.
9. "Change one thing": two or three ideas for the reader's own experiment.

## Analysis

- **Middle:** a table, a graph, a sentence on how sure we are.
- **High:** the mean and its spread, a straight-line fit, the comparison with the accepted value.
- **Undergraduate and up:** error propagation, a weighted fit with residuals, the systematic errors listed, and a statement of what the data rule out.

A result far from the accepted value is not a failed lab. The text shows how to look for the cause.

## Safety at home

1. Only materials of the kits above. The allowed list is a file, `style/materials.yaml`, with the strongest concentration and the largest amount for each age. `chb check` fails on a home lab that uses anything else.
2. Glasses on. Food and laboratory things apart: a cup that was in an experiment does not go back to the kitchen, and nobody tastes an experiment unless the page says that this one is food.
3. **Never mix cleaning products.** Chlorine bleach is not in any kit. The books explain why, with the reaction, because people are hurt by it each year.
4. No strong acids or bases, no drain cleaner, no organic solvents apart from small amounts of rubbing alcohol with no flame in the room, no mains electricity, no closed vessels with gas in them, no electrolysis of salt water, no fire beyond a candle with an adult.
5. Elementary and middle: each activity with heat, glass, small parts or sharp tools has the mark "with an adult".
6. Each lab says how to throw things away. Nothing in a home lab needs more than the sink with water or the waste bin.
7. Each safety box ends with what to do if something goes wrong, and says to call the local poison centre or emergency number.

## Testing the labs

A home lab is released with one of two marks: "tested", when a person did it with the listed kit and sent the readings and a photograph, or "not yet tested by a person", when it was only checked on paper. A reading made by a program for practice carries the word "simulated" in the text, the caption and the file (D14). A minor release needs every home lab of the volume tested, or changed to a data lab. The reader's results from the issue form of the site are added to the page with their consent.
