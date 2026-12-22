"""The numbers of P2, Chapter 11, from section 2 on, for its figures. Each number of the text is checked here."""

# ---------------------------------------------------------------------------- section 2: the tube of the breath tester
N_CR = 0.75e-3 / 294.18                                                      # mol of K2Cr2O7 in the tube (patent)
ETHANOL_MG = 1.5 * N_CR * 46.07 * 1000                                       # mg of ethanol that it can oxidize
assert round(N_CR * 1e6, 2) == 2.55 and round(1.5 * N_CR * 1e6, 2) == 3.82 and round(ETHANOL_MG, 3) == 0.176
assert round(100 * (0.187 / ETHANOL_MG - 1)) == 6
