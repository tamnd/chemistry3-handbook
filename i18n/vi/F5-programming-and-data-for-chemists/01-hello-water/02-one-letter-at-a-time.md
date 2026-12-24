---
title: Từng chữ một
source: content/F5-programming-and-data-for-chemists/01-hello-water/02-one-letter-at-a-time.md
source_hash: 2c818aa4
translator: agent:vi-2026-12
reviewed_by: ""
---

Đưa cho một học sinh dòng chữ `C12H22O11`, bạn ấy đọc: "mười hai carbon, hai mươi hai hydrogen, mười một oxygen". Bạn ấy đã làm hai việc cùng lúc: cắt dòng chữ thành từng mảnh, và nói mỗi mảnh nghĩa là gì. Chương trình sẽ dễ viết hơn nếu tách hai việc ấy thành hai bước. Mục này lo việc cắt.

## Năm cái giỏ {#sec:hlo-five-baskets}

Trong một công thức có thể có những gì? Hãy lấy một nhãn bất kì trên giá và phân loại các kí tự của nó. Bạn chỉ cần năm cái giỏ, như trong @fig:hlo-kinds.

::: figure fig:hlo-kinds {fig=f5-01-kinds-of-characters width=1}
Năm loại kí tự, và việc mà mỗi loại làm trong công thức.
:::

Với máy tính, mỗi kí tự là một con số. Mọi máy tính dùng chung một danh sách dài, trong đó mỗi chữ cái của mỗi bảng chữ cái có một số. `A` mang số 65, `B` mang số 66, và `Z` mang số 90. Các chữ hoa đứng liền nhau, không có chỗ hở, nên chương trình có thể hỏi một kí tự có nằm giữa `A` và `Z` hay không. Chữ thường có dãy số riêng, chữ số cũng vậy. Go có một kiểu dành cho loại số này, gọi là `rune`. Một kí tự đơn lẻ thì viết trong dấu nháy đơn: `'A'`.

Đây là đoạn mã đầu tiên không phải là một chương trình trọn vẹn. Nó có bốn trợ thủ nhỏ, mỗi trợ thủ cho một câu mà chúng ta sẽ hỏi.

```go file=examples/F5/formula/signs.go region=kinds
func isCapital(r rune) bool { return 'A' <= r && r <= 'Z' }
func isSmall(r rune) bool   { return 'a' <= r && r <= 'z' }
func isDigit(r rune) bool   { return '0' <= r && r <= '9' }
func isDot(r rune) bool     { return r == '·' || r == '*' }
```

*Hàm* (function) là một công thức nấu ăn có tên. Giữa hai dấu ngoặc tròn là thứ đi vào, ở đây là một kí tự mang tên `r`. Sau ngoặc là kiểu của thứ đi ra. `bool` là câu trả lời cho một câu hỏi có hay không, và Go viết `true` (đúng) hoặc `false` (sai). Dấu `&&` nghĩa là "và", dấu `||` nghĩa là "hoặc", còn `==` hỏi hai thứ có bằng nhau không. Vậy `isCapital('H')` là đúng, còn `isCapital('a')` là sai.

Các hàm này nằm trong thư mục `examples/F5/formula`. Những chương trình mà bạn khởi động thì ngắn, và chúng gọi các hàm ở đó.

## Một nguyên tử hay hai {#sec:hlo-one-or-two}

Bây giờ hãy trở lại lời dự đoán của bạn. `CO` là carbon monoxide (cacbon monoxit), một chất khí không mùi mà gây chết người. `Co` là cobalt (coban), một kim loại màu xám. Với bạn, hai dòng chữ khác nhau ngay từ cái nhìn đầu tiên. Chương trình thì phải tìm ra chỗ khác nhau ở đúng một nơi: kí tự thứ hai.

::: figure fig:hlo-co-and-co {fig=f5-01-co-and-co width=1}
Hai chất, và hai dòng chữ chỉ khác nhau ở cỡ của một chữ cái. Trong `CO`, chữ thứ hai mở đầu một thứ mới. Trong `Co`, nó thuộc về chữ đứng trước.
:::

Quy tắc chỉ có một câu: *chữ hoa mở đầu một kí hiệu, và chữ thường đi liền sau thì thuộc về kí hiệu ấy.* Những người đặt ra kí hiệu nguyên tố đã chọn sao cho chừng đó là đủ (@sec:sym-case). Muốn cắt một công thức, không ai cần biết bảng các nguyên tố.

::: definition def:hlo-token (Token) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Token** là mảnh nhỏ nhất của văn bản có nghĩa riêng đối với chương trình đọc nó. Trong một công thức, các token là kí hiệu, số nguyên, hai dấu ngoặc và dấu chấm.
:::

`CO` có hai token là `C` và `O`. `Co` có một. Còn `C12H22O11` có chín kí tự nhưng chỉ có sáu token. Bây giờ bạn thấy vì sao từ này có ích: kí tự là thứ chương trình nhìn thấy, còn token là thứ nó dùng được để làm việc.

Đây là quy tắc ấy viết bằng Go. Hàm nhận tất cả các kí tự của công thức và vị trí nơi kí hiệu bắt đầu. Những gì đứng sau hai dấu gạch `//` là lời chú thích cho người đọc, còn máy thì bỏ qua. Trong mã của chúng tôi, lời chú thích viết bằng tiếng Anh, và phần dưới đoạn mã nói lại điều quan trọng bằng tiếng Việt.

```go file=examples/F5/formula/signs.go region=symbol
// symbol reads the symbol that begins at place i: a capital, and a small letter
// when one follows. It gives the symbol and the next place.
func symbol(signs []rune, i int) (string, int) {
    next := i + 1
    if next < len(signs) && isSmall(signs[next]) {
        next = next + 1
    }
    return string(signs[i:next]), next
}
```

Trong đó có vài dấu mới, và sau này bạn sẽ gặp lại tất cả. `[]rune` là một dãy kí tự, và trong Go một dãy như vậy gọi là *slice*. `signs[i]` là kí tự ở vị trí `i`. Vị trí đầu tiên mang số 0 chứ không phải 1, nên bảy kí tự của $\ce{Ca(OH)2}$ đứng ở các vị trí từ 0 đến 6. Phải vài hôm mới quen được. `len(signs)` là số kí tự. `signs[i:next]` là đoạn từ vị trí `i` đến ngay trước vị trí `next`.

Hãy đi theo hàm này với `Co`. Kí hiệu bắt đầu ở vị trí 0, nên `next` là 1. Có hai kí tự, và 1 nhỏ hơn 2, nên ở vị trí 1 có một kí tự. Đó là chữ `o`, một chữ thường. Vậy `next` thành 2. Hàm trả về đoạn từ 0 đến ngay trước 2, tức là `Co`, cùng với vị trí 2, nơi sẽ đọc tiếp. Với `CO`, kí tự ở vị trí 1 không phải là chữ thường, và hàm trả về `C` cùng với 1.

Trong Go, một hàm trả về hai thứ là chuyện bình thường. Ở đây, thứ thứ hai giống như cái kẹp đánh dấu trang. Thiếu nó, hàm tiếp theo không biết phải bắt đầu từ đâu.

Hãy nhìn lại câu hỏi `next < len(signs)`. Vì sao phải có nó? Trong `H2O`, kí hiệu cuối cùng là O, và sau nó không còn gì. Chương trình nào vẫn nhìn vào chỗ đó thì bị dừng ngang giữa chừng. Vì vậy chúng ta hỏi trước xem có kí tự tiếp theo hay không, rồi mới hỏi nó là gì. Dấu `&&` giữ đúng thứ tự ấy.

## Hết vòng này đến vòng khác {#sec:hlo-round}

Công thức có nhiều kí tự, và chúng ta không muốn viết cho mỗi kí tự một dòng. Vẫn là một việc ấy lặp đi lặp lại: nhìn, làm, đi tiếp. Một vòng như vậy gọi là *vòng lặp* (loop). @fig:hlo-loop vẽ nó, và trong Go, nó được viết bằng từ `for`.

::: figure fig:hlo-loop {fig=f5-01-loop-as-a-round width=0.9}
Một vòng lặp. Chừng nào còn một kí tự nữa, chương trình nhìn nó, làm việc của mình, rồi sang vị trí tiếp theo.
:::

Dòng `for i < len(signs) {` nói rằng: chừng nào `i` còn nhỏ hơn số kí tự, hãy làm những gì nằm giữa hai dấu ngoặc nhọn, rồi hỏi lại. Bên trong phải có một dòng làm cho `i` lớn lên. Nếu bạn quên dòng ấy, chương trình cứ nhìn mãi một kí tự, cho đến khi bạn hết kiên nhẫn và dừng nó.

Lần đầu tiên dùng vòng lặp là để đọc một con số. Làm sao hai kí tự `2` và `2` thành hai mươi hai? Không phải bằng phép cộng, vì cộng thì được bốn. Ngay khi có thêm chữ số thứ hai đi sau, số 2 đầu tiên có giá trị gấp mười. Vậy quy tắc là: *mười lần số đang có, cộng với chữ số mới*. Hãy thử trên giấy với 137. Bạn có 0, rồi 1, rồi 13, rồi 137.

::: figure fig:hlo-number {fig=f5-01-number-from-digits width=1}
Hai chữ số thành một số. Chữ cái đứng sau chúng kết thúc số ấy.
:::

```go file=examples/F5/formula/signs.go region=number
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
```

Mấy dòng đầu là hoá học. Trong $\ce{H2O}$, sau chữ O không có chữ số nào, và nhà hoá học nào cũng đọc đó là một nguyên tử oxygen. Vì vậy khi không gặp chữ số, hàm trả lời 1, và vị trí không dịch đi. Dấu `!` nghĩa là "không".

Chỗ lạ là `int(signs[i]-'0')`. Kí tự `2` không phải là số 2. Trong danh sách dài kia, nó mang số 50, còn kí tự `0` mang số 48. Các chữ số đứng liền nhau, nên $50 - 48 = 2$ chính là thứ chúng ta cần. Từ `int` biến nó thành một số nguyên bình thường.

## Cắt trọn công thức {#sec:hlo-cut}

Bây giờ vòng lặp, kí hiệu và con số cùng làm việc. Ở mỗi vị trí, chương trình hỏi kí tự ở đó thuộc loại nào. Chữ hoa thì đọc một kí hiệu. Chữ số thì đọc một con số. Còn lại, dấu ngoặc hay dấu chấm, thì tự nó là một mảnh.

```go file=examples/F5/formula/signs.go region=cut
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
```

Với `[]rune(text)`, xâu trở thành một dãy kí tự. `[]string{}` là một dãy xâu, lúc này còn trống. `append` đặt thêm một mảnh vào cuối dãy. `switch` xét các trường hợp của nó từ trên xuống và chọn trường hợp đúng đầu tiên. Dấu gạch thấp `_` nghĩa là "cái này tôi không cần": ở đây chúng ta chỉ cần cái kẹp đánh dấu trang, không cần đến kí hiệu hay con số.

Một chương trình ngắn gọi `Cut` với công thức của đường ăn và in các mảnh ra:

```text
$ go run ./F5/cmd/01-cut
1 C
2 12
3 H
4 22
5 O
6 11
```

::: figure fig:hlo-cut {fig=f5-01-cut-the-formula width=1 interactive=cut-the-formula}
Chỗ nào chương trình cắt và chỗ nào không. Trên trang web, bạn đặt cái kéo vào từng vị trí của bốn công thức.
:::

## Lỗi lệch một {#sec:hlo-slip}

Trong mọi chương trình, một trong những lỗi hay gặp nhất là lệch đi một vị trí. Giả sử có người viết vòng lặp thế này:

```text
for i < len(signs)-1 {
```

Người ấy nghĩ: vị trí đếm từ 0, vậy vị trí cuối cùng là `len(signs)-1`, và mình dừng ở đó. Nửa đầu thì đúng. Nhưng "nhỏ hơn" vốn đã bỏ điểm cuối ra ngoài, nên bây giờ mất thêm một vị trí nữa. Người ấy thử với đường ăn, và cả sáu mảnh đều ra. Chạy rồi! Sau đó có ai gõ $\ce{H2O}$, và oxygen biến mất.

::: figure fig:hlo-slip {fig=f5-01-slip-of-one width=1}
Lỗi lệch một. Con số cuối cùng của đường ăn có hai chữ số. Chương trình kịp bắt đầu đọc nó và lấy cả hai chữ số, nên lỗi không lộ ra.
:::

Vì sao đường ăn che được lỗi? Khi đứng ở vị trí 7, chương trình đọc số 11 với cả hai chữ số, và công thức tự kết thúc ở đó. Với nước, mảnh cuối cùng chỉ có một kí tự, và vòng lặp dừng ngay trước nó.

Một ví dụ chạy được chẳng chứng minh được bao nhiêu. Bạn cần những trường hợp nhỏ và những trường hợp ở rìa: công thức chỉ có một kí tự, công thức kết thúc bằng chữ hoa, công thức kết thúc bằng chữ số. Chương 2 biến điều này thành thói quen.

::: figure fig:hlo-check-cut {fig=f5-01-check-cut width=0.8}
Dùng cho phần tự kiểm tra: một công thức có bảy kí tự.
:::

::: check chk:one-letter-at-a-time
1. Cắt công thức trong @fig:hlo-check-cut thành các token. Có bao nhiêu kí tự, và bao nhiêu token?
2. `Cut` cắt các dòng chữ `NaCl`, `NACL` và `nacl` thành gì? Không cần bảng nguyên tố nào.
3. Đi theo hàm `number` với các chữ số của $\ce{C60}$. Ghi lại `n` sau mỗi vòng.
4. Bạn bỏ câu hỏi `next < len(signs)` ra khỏi hàm `symbol`. Với công thức nào trong ba công thức sau thì chương trình gặp rắc rối: `CO2`, `CaO`, `NaCl`?
:::

Chúng ta đã có các mảnh. Nhưng số 2 sau dấu ngoặc vẫn chỉ là một mảnh, và chưa ai nói cho nó biết nó đếm cái gì.
