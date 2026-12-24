// Command 13-sums prints the checksums and the sums of Section 13.3.
package main

import (
	"crypto/sha256"
	"fmt"
	"os"
	"strings"
)

func main() {
	// region texts
	for _, text := range []string{"H2O", "H20", "H2O\n"} {
		fmt.Printf("%-7q %x\n", text, sha256.Sum256([]byte(text)))
	}
	// endregion

	body, err := os.ReadFile("../data/P4/frere-enzyme/extract/readings.csv")
	if err != nil {
		fmt.Println(err)
		return
	}
	text := string(body)
	other := strings.Replace(text, "403,48.0,0.2387", "403,48.0,0.2388", 1)
	a, b := fmt.Sprintf("%x", sha256.Sum256([]byte(text))), fmt.Sprintf("%x", sha256.Sum256([]byte(other)))
	fmt.Println(len(text), "characters, one of them changed:", text != other)
	fmt.Println(a)
	fmt.Println(b)
	fmt.Println(changed(a, b), "of 64 signs are different")

	// The mean over many changes of one character, all over the file.
	sum, n := 0, 0
	for i := 0; i < len(text); i += 7 {
		sign := "x"
		sum += changed(a, fmt.Sprintf("%x", sha256.Sum256([]byte(text[:i]+sign+text[i+1:]))))
		n++
	}
	fmt.Printf("%d changes of one character: %.1f signs in the mean\n", n, float64(sum)/float64(n))

	// region orders
	// mass adds the atoms of a formula one after the other, in this order.
	mass := func(order string) float64 {
		of := map[rune]float64{'H': 1.008, 'C': 12.011, 'O': 15.999}
		sum := 0.0
		for _, atom := range order {
			sum = sum + of[atom]
		}
		return sum
	}
	one := mass("CCCCCCHHHHHHHHHHHHOOOOOO")
	two := mass("CHHOCHHOCHHOCHHOCHHOCHHO")
	fmt.Println(one, two, one == two)
	// endregion
	for _, form := range []string{"%v", "%.3f"} {
		x, y := fmt.Sprintf(form, one), fmt.Sprintf(form, two)
		a, b := sha256.Sum256([]byte(x)), sha256.Sum256([]byte(y))
		fmt.Printf("%s %x   %s %x\n", x, a[:4], y, b[:4])
	}

	// How soon do two of the texts 1, 2, 3 ... get the same first signs?
	for _, signs := range []int{2, 4, 6} {
		first := map[string]int{}
		for i := 1; ; i++ {
			start := fmt.Sprintf("%x", sha256.Sum256([]byte(fmt.Sprint(i))))[:signs]
			if j, found := first[start]; found {
				fmt.Printf("%d signs: the texts %d and %d both begin with %s\n", signs, j, i, start)
				break
			}
			first[start] = i
		}
	}
}

// changed counts the places at which two texts of one length are different.
func changed(a, b string) int {
	n := 0
	for i := range a {
		if a[i] != b[i] {
			n++
		}
	}
	return n
}
