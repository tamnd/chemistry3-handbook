package formula

// region kinds
func isCapital(r rune) bool { return 'A' <= r && r <= 'Z' }
func isSmall(r rune) bool   { return 'a' <= r && r <= 'z' }
func isDigit(r rune) bool   { return '0' <= r && r <= '9' }
func isDot(r rune) bool     { return r == '·' || r == '*' }

// endregion

// region symbol
// symbol reads the symbol that begins at place i: a capital, and a small letter
// when one follows. It gives the symbol and the next place.
func symbol(signs []rune, i int) (string, int) {
	next := i + 1
	if next < len(signs) && isSmall(signs[next]) {
		next = next + 1
	}
	return string(signs[i:next]), next
}

// endregion

// region number
// number reads the digits that begin at place i, and gives the number and the next place.
// Where no digit stands, the number is 1.
func number(signs []rune, i int) (int, int) {
	if i == len(signs) || !isDigit(signs[i]) {
		return 1, i
	}
	n := 0
	for i < len(signs) && isDigit(signs[i]) {
		n = 10*n + int(signs[i]-'0')
		i = i + 1
	}
	return n, i
}

// endregion

// region cut
// Cut cuts a formula into its pieces: symbols, numbers, and single signs for the rest.
func Cut(text string) []string {
	signs := []rune(text)
	pieces := []string{}
	i := 0
	for i < len(signs) {
		next := i + 1
		switch {
		case isCapital(signs[i]):
			_, next = symbol(signs, i)
		case isDigit(signs[i]):
			_, next = number(signs, i)
		}
		pieces = append(pieces, string(signs[i:next]))
		i = next
	}
	return pieces
}

// endregion
