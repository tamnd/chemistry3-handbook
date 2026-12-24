// The short programs of the figures, the questions and the problems of Chapter 12, so that the outputs in the book come from a run.
// It asks nobody.
//
//	go run ./F5/cmd/12-check
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/ask"
)

func main() {
	fmt.Println("numbers with their last digit")
	for _, number := range []string{
		"7732-18-5", "7732-81-5", "7647-14-5", "57-50-1", "58-08-2", "50-78-2", "14808-60-7", "144-55-8",
		"497-19-8", "471-34-1", "56-81-5", "77-92-9", "57-13-6", "64-19-7",
		"58-80-2", "57-05-1", "7647-41-5", "77-29-9", "471-43-1", "7732-18-6", "57-501", "50-73-2",
	} {
		err := ask.CheckNumber(number)
		if err == nil {
			fmt.Println(number, "agrees")
		} else {
			fmt.Println(err)
		}
	}

	fmt.Println("single mistakes and swaps that nobody sees, in all numbers of a kind")
	mistakes()

	fmt.Println("the cell of ice with other counts of molecules")
	for _, units := range []float64{2, 4, 8} {
		fmt.Printf("%.0f  %.3f g/cm³\n", units, ask.Density(units, 18.015, 129.171))
	}
	fmt.Println("salt, 4 units in a cube with the edge 5.640 Å")
	fmt.Printf("%.3f g/cm³\n", ask.Density(4, 58.44, 5.640*5.640*5.640))

	fmt.Println("a record with a wrong name for the mass, and one with an old unit")
	for _, answer := range []string{
		`{"number": "7732-18-5", "name": "water", "formula": "H2O", "mas": 18.015, "unit": "g/mol", "source": "computed in Chapter 1"}`,
		`{"number": "7732-18-5", "name": "water", "formula": "H2O", "mass": 0.018015, "unit": "kg/mol", "source": "computed in Chapter 1"}`,
		"<!doctype html>\n<title>Sorry</title>",
	} {
		record, err := ask.Read([]byte(answer))
		if err == nil {
			err = record.Check()
		}
		fmt.Println(err)
	}

	fmt.Println("rules")
	rules := "User-agent: *\nDisallow: /drafts/\nAllow: /drafts/old/\n\nUser-agent: picture-collector\nDisallow: /"
	for _, path := range []string{"/record/water", "/drafts/water", "/drafts/old/water"} {
		fmt.Println(path, "closed:", ask.Closed(rules, "ask-lab/1.0", path))
	}
}

// mistakes changes one digit of 7732-18-5 in every way, and then swaps neighbours, and counts what the last digit does not see.
func mistakes() {
	digits := "7732185"
	missed, all := 0, 0
	for i := range digits {
		for r := '0'; r <= '9'; r++ {
			wrong := digits[:i] + string(r) + digits[i+1:]
			if wrong == digits {
				continue
			}
			all++
			if int(wrong[6]-'0') == ask.LastDigit(wrong[:6]) {
				missed++
				fmt.Println("not seen:", wrong[:4]+"-"+wrong[4:6]+"-"+wrong[6:])
			}
		}
	}
	fmt.Println(all, "single mistakes,", missed, "not seen")
	for i := 0; i+1 < len(digits); i++ {
		wrong := digits[:i] + digits[i+1:i+2] + digits[i:i+1] + digits[i+2:]
		seen := int(wrong[6]-'0') != ask.LastDigit(wrong[:6])
		fmt.Println("swap", wrong[:4]+"-"+wrong[4:6]+"-"+wrong[6:], "seen:", seen)
	}
}
