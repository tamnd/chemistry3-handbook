package ask

// Pair is a key with its two values, one from each list.
type Pair struct {
	Key, A, B string
}

// region join
// Join brings two lists together by their keys.
// It also gives the keys that only one list has.
func Join(a, b []Row) (pairs []Pair, onlyA, onlyB []string) {
	inB := map[string]string{}
	for _, row := range b {
		inB[row.Key] = row.Value
	}
	inA := map[string]bool{}
	for _, row := range a {
		inA[row.Key] = true
		value, found := inB[row.Key]
		if found {
			pairs = append(pairs, Pair{row.Key, row.Value, value})
		} else {
			onlyA = append(onlyA, row.Key)
		}
	}
	for _, row := range b {
		if !inA[row.Key] {
			onlyB = append(onlyB, row.Key)
		}
	}
	return pairs, onlyA, onlyB
}

// endregion

// Row is one line of a list: a key and what belongs to it.
type Row struct {
	Key, Value string
}

// Twice gives the keys that stand in a list more than once. Such a list is mended by a person before it is joined.
func Twice(list []Row) []string {
	seen, twice := map[string]int{}, []string{}
	for _, row := range list {
		seen[row.Key]++
		if seen[row.Key] == 2 {
			twice = append(twice, row.Key)
		}
	}
	return twice
}
