// Six shapes of one molecule in six pairs of files, and what happens when the two lists have different orders.
// All numbers are invented.
//
//	go run ./F5/cmd/02-files
package main

import (
	"fmt"
	"sort"
)

func main() {
	// region order
	fmt.Println("shape-2" < "shape-10")
	// endregion

	names := []string{"shape-1", "shape-2", "shape-3", "shape-10", "shape-11", "shape-12"}
	sort.Strings(names)
	fmt.Println(names)

	shares := map[string]float64{"shape-1": 0.40, "shape-2": 0.25, "shape-3": 0.15, "shape-10": 0.10, "shape-11": 0.06, "shape-12": 0.04}
	shifts := map[string]float64{"shape-1": 171.0, "shape-2": 176.0, "shape-3": 173.0, "shape-10": 169.0, "shape-11": 178.0, "shape-12": 174.0}
	counted := []string{"shape-1", "shape-2", "shape-3", "shape-10", "shape-11", "shape-12"}

	byName, byPlace, total := 0.0, 0.0, 0.0
	for i := range counted {
		byName += shares[counted[i]] * shifts[counted[i]]
		byPlace += shares[counted[i]] * shifts[names[i]]
		total += shares[counted[i]]
		fmt.Println(counted[i], shares[counted[i]], shifts[counted[i]], "|", names[i], shifts[names[i]])
	}
	fmt.Printf("paired by name  %.2f\npaired by place %.2f\nsum of shares %.2f\n", byName, byPlace, total)
}
