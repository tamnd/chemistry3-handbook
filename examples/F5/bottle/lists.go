package bottle

// region well
// Well is the list for the water of the well: fifteen species from five stones.
// The constants are for 25 °C. They stand in the file wateq4f.dat of the program PHREEQC,
// and the one of H3PO4 in its file phreeqc.dat.
func Well() []Species {
	return []Species{
		{"H+", 0, 1, Parts{"H+": 1}},
		{"Ca+2", 0, 2, Parts{"Ca+2": 1}},
		{"CO3-2", 0, -2, Parts{"CO3-2": 1}},
		{"PO4-3", 0, -3, Parts{"PO4-3": 1}},
		{"NH3", 0, 0, Parts{"NH3": 1}},
		{"OH-", -14.000, -1, Parts{"H+": -1}},
		{"HCO3-", 10.329, -1, Parts{"H+": 1, "CO3-2": 1}},
		{"CO2", 16.681, 0, Parts{"H+": 2, "CO3-2": 1}},
		{"HPO4-2", 12.346, -2, Parts{"H+": 1, "PO4-3": 1}},
		{"H2PO4-", 19.553, -1, Parts{"H+": 2, "PO4-3": 1}},
		{"H3PO4", 21.721, 0, Parts{"H+": 3, "PO4-3": 1}},
		{"NH4+", 9.252, 1, Parts{"H+": 1, "NH3": 1}},
		{"CaHCO3+", 11.435, 1, Parts{"H+": 1, "Ca+2": 1, "CO3-2": 1}},
		{"CaCO3", 3.224, 0, Parts{"Ca+2": 1, "CO3-2": 1}},
		{"CaHPO4", 15.085, 0, Parts{"H+": 1, "Ca+2": 1, "PO4-3": 1}},
	}
}

// endregion

// region only
// Only keeps the species that are made of these stones and of nothing else.
func Only(species []Species, stones []string) []Species {
	kept := []Species{}
	for _, s := range species {
		all := true
		for stone := range s.Parts {
			all = all && has(stones, stone)
		}
		if all {
			kept = append(kept, s)
		}
	}
	return kept
}

// endregion

// Change gives a new list in which one species has another constant.
func Change(species []Species, name string, logK float64) []Species {
	list := []Species{}
	for _, s := range species {
		if s.Name == name {
			s.LogK = logK
		}
		list = append(list, s)
	}
	return list
}

// Acid is the list for acetic acid in water. HAc is the whole acid and Ac- is its ion.
func Acid() []Species {
	return []Species{
		{"H+", 0, 1, Parts{"H+": 1}},
		{"Ac-", 0, -1, Parts{"Ac-": 1}},
		{"OH-", -14.000, -1, Parts{"H+": -1}},
		{"HAc", 4.757, 0, Parts{"H+": 1, "Ac-": 1}},
	}
}

// Lemon is the list for citric acid with soda. Cit-3 is the ion that lost all three H+.
// The constants are the pKa of Chapter 13 of Mathematics for Chemists, added up from the last one.
func Lemon() []Species {
	return []Species{
		{"H+", 0, 1, Parts{"H+": 1}},
		{"Cit-3", 0, -3, Parts{"Cit-3": 1}},
		{"OH-", -14.000, -1, Parts{"H+": -1}},
		{"HCit-2", 5.68, -2, Parts{"H+": 1, "Cit-3": 1}},
		{"H2Cit-", 10.06, -1, Parts{"H+": 2, "Cit-3": 1}},
		{"H3Cit", 13.02, 0, Parts{"H+": 3, "Cit-3": 1}},
	}
}
