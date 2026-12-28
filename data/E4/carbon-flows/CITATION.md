# Citation

- A. Aiuppa, T. P. Fischer, T. Plank and P. Bani, *CO2 flux emissions from the Earth's most actively degassing volcanoes, 2005-2015*, Scientific Reports 9, 5442 (2019), doi 10.1038/s41598-019-41901-y. The book reference is `aiuppa2019`.
- T. P. Fischer and others, *The emissions of CO2 and other volatiles from the world's subaerial volcanoes*, Scientific Reports 9, 18716 (2019), doi 10.1038/s41598-019-54682-1. The book reference is `fischer2019volcanoes`.
- C. Kaufhold, M. Willeit, B. Liu and A. Ganopolski, *Assessing the lifetime of anthropogenic CO2 and its sensitivity to different carbon cycle processes*, Biogeosciences 22, 2767-2801 (2025), doi 10.5194/bg-22-2767-2025, Section 2 and Table E2. The book reference is `kaufhold2025`.

## What it holds

`extract/flows.csv` has single flows from the text of the three papers, each with its unit, its uncertainty or range, and its paper. "Quoted" means that the paper takes the number from an older one. `extract/decay.csv` has the fit of Table E2 for emissions of 1000 billion tonnes of carbon: three shares $A$ and three times $\tau$ in years. The table has five more sizes. We took only this one, because its shares add up to the peak of the paper, and those of the others do not in our own check.

## Uncertainty

- The papers give one standard deviation with ±. The range 66 to 540 is the spread of older sums, and the range 40 to 114 that of the carbon at the trenches.
- The first paper has only the volcanoes whose sulfur dioxide a satellite can see. The authors of the second call their value for soils and lakes preliminary.
- The flows from rock are those of one model before industry, and no measurement.
- The runs of the model are 100,000 years long. A fit used after that time is a continuation.
