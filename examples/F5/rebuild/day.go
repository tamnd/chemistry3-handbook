package rebuild

// region day
// FirstBad looks for the first bad one of n steps by halving. After it, all steps are bad.
// It gives this step, and the steps at which it looked.
func FirstBad(n int, good func(step int) bool) (int, []int) {
	first, last := 1, n
	looks := []int{}
	for first < last {
		middle := (first + last) / 2
		looks = append(looks, middle)
		if good(middle) {
			first = middle + 1
		} else {
			last = middle
		}
	}
	return first, looks
}

// endregion
