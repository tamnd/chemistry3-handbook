// How many questions a program sends in an hour, and how long the queue becomes at a service.
// It asks nobody. It only counts.
//
//	go run ./F5/cmd/12-hour
package main

import "fmt"

func main() {
	const answer = 0.1 // seconds for one answer
	for _, pause := range []float64{0, 1, 5} {
		fmt.Printf("pause %.0f s: %.0f questions in an hour\n", pause, 3600/(answer+pause))
	}
	fmt.Println("a list of 50 records with a store: 50 on the first day, 0 on the second")

	fmt.Println("ten programs that do not wait for their answers, and a service that answers 2 in a second")
	fmt.Println("pause, questions in a second, queue after a minute")
	for _, pause := range []int{1, 2, 3, 4, 5, 6, 8, 10} {
		fmt.Printf("%d s  %.2f  %d\n", pause, 10/float64(pause), queue(10, pause, 2, 60))
	}
	fmt.Println("the same with 1000 programs and a service that answers 100 in a second")
	for _, pause := range []int{1, 5, 10, 20} {
		fmt.Printf("%d s  %.2f  %d\n", pause, 1000/float64(pause), queue(1000, pause, 100, 60))
	}
}

// region queue
// queue counts second by second: the programs take turns, and the service answers what it can.
func queue(programs, pause, answers, seconds int) int {
	waiting := 0
	for t := 0; t < seconds; t++ {
		for p := 0; p < programs; p++ {
			if (t+p)%pause == 0 {
				waiting++
			}
		}
		waiting = max(0, waiting-answers)
	}
	return waiting
}

// endregion
