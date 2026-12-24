// Package ask puts questions to a service of data, one at a time, and keeps the answers.
// It also checks what comes back: a number by its last digit, a mass by its formula, a crystal by its density.
package ask

import (
	"fmt"
	"strconv"
	"strings"
)

// region digit
// LastDigit takes all digits of a CAS number but the last, and gives the last one.
func LastDigit(digits string) int {
	sum := 0
	for i, r := range digits {
		place := len(digits) - i // counted from the right: 1, 2, 3
		sum = sum + place*int(r-'0')
	}
	return sum % 10
}

// endregion

// region number
// CheckNumber gives no error when the last digit of a CAS number agrees with the others.
func CheckNumber(number string) error {
	parts := strings.Split(number, "-")
	if !threeParts(parts) {
		return fmt.Errorf("%q: expected 2 to 7 digits, 2 digits and 1 digit, with hyphens",
			number)
	}
	need := LastDigit(parts[0] + parts[1])
	if parts[2] != strconv.Itoa(need) {
		return fmt.Errorf("%s: the last digit is %s, and the other digits need %d",
			number, parts[2], need)
	}
	return nil
}

// endregion

// threeParts says whether the parts have the lengths of a CAS number and only digits.
func threeParts(parts []string) bool {
	if len(parts) != 3 || len(parts[0]) < 2 || len(parts[0]) > 7 || len(parts[1]) != 2 || len(parts[2]) != 1 {
		return false
	}
	for _, r := range strings.Join(parts, "") {
		if r < '0' || r > '9' {
			return false
		}
	}
	return parts[0][0] != '0'
}
