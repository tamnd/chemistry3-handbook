package graph

import (
	"fmt"
	"slices"
)

// region degree
// First gives each atom the number of its neighbours.
func First(m Molecule) []int {
	numbers := []int{}
	for _, list := range Neighbours(m) {
		numbers = append(numbers, len(list))
	}
	return numbers
}

// Round gives each atom a new number: the sum of the numbers of its neighbours.
func Round(m Molecule, numbers []int) []int {
	sums := make([]int, len(numbers))
	for i, list := range Neighbours(m) {
		for _, j := range list {
			sums[i] = sums[i] + numbers[j]
		}
	}
	return sums
}

// endregion

// region differ
// Labels writes the letter of each atom with its number, in one order for every molecule.
func Labels(m Molecule, numbers []int) []string {
	labels := []string{}
	for i, atom := range m.Atoms {
		labels = append(labels, fmt.Sprint(atom.Name, numbers[i]))
	}
	slices.Sort(labels)
	return labels
}

// Differ says true when the labels of a round do not agree: these are two molecules.
// False says only that so many rounds did not find a difference.
func Differ(a, b Molecule, rounds int) bool {
	x, y := First(a), First(b)
	for n := 0; n < rounds; n++ {
		if !slices.Equal(Labels(a, x), Labels(b, y)) {
			return true
		}
		x, y = Round(a, x), Round(b, y)
	}
	return !slices.Equal(Labels(a, x), Labels(b, y))
}

// endregion
