---
title: Tám ngọn đèn xanh
source: content/F5-programming-and-data-for-chemists/02-tests/01-eight-green-lamps.md
source_hash: 67333e3f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn kiểm thử cái đang chạy tốt. Hầu như ai cũng vậy. Bạn viết một chương trình cho công thức, gõ nước vào, kết quả đúng, và bạn thấy vui. Niềm vui ấy là thật, nhưng nước lại là công thức duy nhất không thể nào sai.

## Bài kiểm thử là gì {#sec:tst-what}

Bạn đã kiểm thử từ trang đầu của tập sách này. Bạn biết trước nước là 18,015 g/mol, chương trình nói 18.015, và bạn so hai con số. Bài kiểm thử trong chương trình cũng có đúng ba phần ấy, chỉ khác là phần thứ ba do máy làm.

::: definition def:tst-unit-test (Bài kiểm thử đơn vị) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bài kiểm thử đơn vị** là một chương trình nhỏ: nó đưa một đầu vào cho một phần của chương trình khác, so kết quả với một đáp án đã biết từ nơi khác, và lên tiếng khi hai bên khác nhau.
:::

Mấy chữ "từ nơi khác" là phần nặng nhất. Nếu bạn chạy bộ phân tích cú pháp, chép câu trả lời của nó rồi gọi đó là đáp án, thì bạn chỉ thử xem hôm nay chương trình có nói như hôm qua hay không. Việc ấy cũng có ích. Nhưng nó không cho bạn biết câu trả lời có đúng không. Với các công thức của chúng ta, "nơi khác" là cây bút chì: có người đếm các nguyên tử.

Nhiều công cụ báo kết quả bằng một ngọn đèn. Đèn *xanh* nếu hai câu trả lời khớp nhau, *đỏ* nếu không khớp. Chúng ta cũng sẽ nói đến đèn, dù trên phần lớn màn hình đó chỉ là chữ.

Trong Go, bài kiểm thử nằm trong một tệp riêng, *tệp kiểm thử*, có tên kết thúc bằng `_test.go`. Công cụ tìm trong tệp ấy mọi hàm có tên bắt đầu bằng `Test`. Đây là bài kiểm thử cho nước:

```go file=examples/F5/hunt/right/parser_test.go region=water
func TestWater(t *testing.T) {
    atoms, err := Parse("H2O")
    if err != nil || atoms["H"] != 2 || atoms["O"] != 1 {
        t.Errorf("H2O: got %v and %v, want 2 H and 1 O", atoms, err)
    }
}
```

Công cụ trao cho hàm một người giúp việc tên là `t`. Dấu sao trong `*testing.T` nghĩa là bài kiểm thử và công cụ nói chuyện với cùng một người giúp việc, chứ không phải với một bản sao. Dòng thứ ba hỏi ba điều: có lỗi không, số H có khác hai không, số O có khác một không? Hai vạch `||` nghĩa là "hoặc". Nếu một trong ba điều xảy ra thì `t.Errorf` viết một câu và bật đèn đỏ. Cả chương trình nằm trong thư mục `examples/F5/hunt` của kho mã của cuốn sách. Một dòng lệnh là chạy hết các bài kiểm thử của nó:

```text
$ go test ./F5/hunt/right
ok      github.com/tamnd/chemistry3-handbook/examples/F5/hunt/right
```

Bản đúng có đèn xanh. Cả tám bản sao cũng vậy.

## Bảng bài kiểm thử và lỗi {#sec:tst-table}

Hãy mở tám bản sao và ghi lại mỗi bản sai ở đâu. Chúng ta đánh số các lỗi, và chưa nói bản nào mang lỗi nào.

1. Chỉ đọc chữ cái đầu của kí hiệu.
2. Chỉ đọc chữ số cuối của con số.
3. Bỏ qua con số sau dấu ngoặc.
4. Con số sau dấu ngoặc chỉ tính cho nguyên tử cuối cùng.
5. Khi một nguyên tố xuất hiện lần thứ hai trong cùng một phần, số đếm mới thay thế số cũ. Phần trong ngoặc là một phần riêng, và phần sau dấu chấm cũng vậy.
6. Bỏ qua con số đứng trước nước trong muối ngậm nước.
7. Gặp thứ không biết thì bỏ qua.
8. Đến cuối, không ai hỏi xem còn dấu ngoặc nào đang mở không.

Không lỗi nào ngớ ngẩn. Mỗi lỗi là một dòng mà một người đang mệt có thể viết ra.

::: example ex:tst-which-catches (Bài nào làm lộ lỗi nào?)
Lấy $\ce{Ca(OH)2}$ và dùng bút chì đi dọc danh sách. Đáp án đúng là Ca 1, O 2, H 2.

*Lỗi 1:* `Ca` bị đọc thành `C`, nên trong danh sách có carbon. Đèn đỏ. *Lỗi 2:* con số duy nhất là 2, và nó có một chữ số. Đèn xanh. *Lỗi 3:* số 2 bị bỏ qua, và ta được Ca 1, O 1, H 1. Đèn đỏ. *Lỗi 4:* số 2 chỉ tính cho H: Ca 1, O 1, H 2. Đèn đỏ. *Lỗi 5:* không nguyên tố nào xuất hiện hai lần. Đèn xanh. *Lỗi 6, 7, 8:* không có dấu chấm, không có gì lạ, và dấu ngoặc đã đóng. Đèn xanh.

Vậy riêng công thức này làm lộ ba trong tám lỗi. Bây giờ hãy làm như thế với nước. Bạn sẽ được tám lần đèn xanh.
:::

Chín đầu vào và tám lỗi thì có 72 câu hỏi. Chúng tôi đã cho các chương trình trả lời hết, và @fig:tst-against ghi lại các câu trả lời.

::: figure fig:tst-against {fig=f5-02-tests-against-bugs width=1}
Chín bài kiểm thử và tám lỗi. Dấu chéo là đèn đỏ. Hai đầu vào cuối không phải là công thức, và ở đó bài kiểm thử đòi một thông báo lỗi.
:::

Hãy đọc bảng theo hai hướng. Mỗi hàng cho biết một bài kiểm thử nhìn thấy những gì. Hàng của nước thì trống. Mỗi cột cho biết những bài nào nhìn thấy một lỗi. Các cột 2, 5, 6, 7 và 8 mỗi cột chỉ có một dấu chéo. Vậy kiểu gì cũng cần năm bài: đường saccharose (đường mía), acetic acid (axit axetic), phèn xanh, `Water` và `Ca(OH2`. Còn lại lỗi 3 và lỗi 4. Thêm một công thức có dấu ngoặc với con số đứng sau là thấy cả hai. Như thế là sáu, và với chín đầu vào này thì ít hơn sáu là không đủ.

Cũng nên để ý hai đầu vào cuối là gì. `Water` không phải là công thức, `Ca(OH2` cũng không. Đáp án mong muốn là một lời từ chối. Bản sao hay bỏ qua thứ nó không biết thì nhận luôn `Water`, không tìm thấy nguyên tố nào, và in ra khối lượng 0.000 g/mol mà không nói một lời. Chỉ một đầu vào sai mới làm lộ điều đó.

::: figure fig:tst-pick {fig=f5-02-pick-your-tests width=1 interactive=pick-your-tests}
Ba bài kiểm thử được chọn, và bốn lỗi lọt qua. Trên trang web, bạn tự chọn các bài. Bạn có tìm được một bộ sáu bài không để lọt lỗi nào không?
:::

## Chọn như thế nào {#sec:tst-choose}

Chúng ta tìm được sáu bài ấy vì đã có danh sách lỗi. Với chương trình của chính bạn thì không ai đưa cho bạn một danh sách như vậy. Cái bạn có là các quy tắc của chương trình, và quy tắc nào cũng có thể bị viết sai. Vậy hãy đi qua từng quy tắc và hỏi: nếu quy tắc này sai thì đầu vào nào sẽ cho kết quả sai?

::: algorithm alg:tst-choose (Chọn bài kiểm thử)
1. *Mỗi quy tắc một bài:* một đầu vào cần đến quy tắc này, và cần càng ít thứ khác càng tốt.
2. *Mỗi biên một bài:* đầu vào nhỏ nhất, lớn nhất, vị trí đầu và vị trí cuối, chữ số 0 và chữ số 9.
3. *Mỗi thông báo lỗi một đầu vào sai*, cho mọi thông báo mà chương trình có thể đưa ra.
4. Viết đáp án mong muốn ra trước, rồi mới chạy chương trình.
5. Giữ lại mọi bài đã từng có đèn đỏ. Lỗi của nó có thể quay lại.
:::

Hãy nhìn lại hàng của $\ce{Al2(SO4)3}$ trong @fig:tst-against. Nó làm lộ đúng ba lỗi mà $\ce{Ca(OH)2}$ đã làm lộ. Bạn giữ bài nào? Bài ngắn hơn, và @fig:tst-smallest cho thấy lí do. Khi đèn đỏ, phải có người tìm ra vì sao. Một công thức dài có nhiều chỗ có thể sai. Công thức ngắn nhất mà đèn vẫn đỏ thì chỉ thẳng ngón tay vào chỗ ấy.

::: figure fig:tst-smallest {fig=f5-02-smallest-input width=1}
Một đèn đỏ, và đầu vào được rút ngắn dần chừng nào đèn còn đỏ. Bộ phân tích cú pháp không bận tâm rằng dòng chữ thứ ba không phải là công thức của chất nào.
:::

Cách này dùng được cả khi đầu vào không do bạn chọn. Một đồng nghiệp gửi cho bạn một dòng chín mươi kí tự cho kết quả sai. Hãy cắt đôi nó. Có nửa nào vẫn đỏ không? Cắt tiếp. Sau vài bước, bạn có một đầu vào đủ ngắn để dò bằng bút chì.

## Nhiều trường hợp, một vòng lặp {#sec:tst-cases}

Viết sáu bài thành sáu hàm thì phải viết sáu lần những dòng giống nhau. Vì thế chúng ta xếp các trường hợp vào một bảng và viết phần so sánh một lần (@fig:tst-cases).

::: figure fig:tst-cases {fig=f5-02-table-of-cases width=1}
Phần trên là dữ liệu, phần dưới là một vòng lặp. Thêm một bài kiểm thử chỉ tốn một dòng.
:::

Cho mỗi hàng của bảng, chúng ta cần một cái hộp có hai ngăn: một dòng chữ và một danh sách. Go gọi hộp như thế là `struct`. Bạn ghi tên và kiểu của từng ngăn, rồi về sau hỏi một ngăn bằng dấu chấm, như `c.text`:

```go file=examples/F5/hunt/right/parser_test.go region=table
func TestAtoms(t *testing.T) {
    cases := []struct {
        text string
        want map[string]int
    }{
        {"C12H22O11", map[string]int{"C": 12, "H": 22, "O": 11}},
        {"Ca(OH)2", map[string]int{"Ca": 1, "O": 2, "H": 2}},
        {"CH3COOH", map[string]int{"C": 2, "H": 4, "O": 2}},
        {"CuSO4·5H2O", map[string]int{"Cu": 1, "S": 1, "O": 9, "H": 10}},
    }
    for _, c := range cases {
        atoms, err := Parse(c.text)
        if err != nil || fmt.Sprint(atoms) != fmt.Sprint(c.want) {
            t.Errorf("%s: got %v and %v, want %v", c.text, atoms, err, c.want)
        }
    }
}
```

Nửa đầu là dữ liệu. Bạn có thể đưa nó cho một nhà hoá học chưa từng thấy chương trình nào, và người ấy kiểm tra được. Nửa sau đi qua từng hàng. Không thể dùng `!=` để so sánh hai map, nên chúng ta nhờ `fmt.Sprint` biến mỗi map thành một dòng chữ. Nó viết các nguyên tố theo thứ tự bảng chữ cái, nên hai danh sách bằng nhau cho hai dòng chữ giống nhau.

Hai đầu vào sai có một vòng lặp riêng. Ở đây, *không có* lỗi mới làm đèn đỏ:

```go file=examples/F5/hunt/right/parser_test.go region=bad
func TestBad(t *testing.T) {
    for _, text := range []string{"Water", "Ca(OH2"} {
        atoms, err := Parse(text)
        if err == nil {
            t.Errorf("%s: got %v, want an error", text, atoms)
        }
    }
}
```

Trong câu của một đèn đỏ nên có gì? Ở @sec:hlo-messages, chúng ta đòi bộ phân tích cú pháp nói đã gặp gì, ở đâu, và đáng lẽ phải là gì. Bài kiểm thử cũng nợ bạn điều ấy. Câu "Test failed" (kiểm thử không đạt) bắt bạn quay lại từ đầu. Còn dòng tốt trong @fig:tst-red-lamp thì gần như nói luôn phải xem quy tắc nào.

::: figure fig:tst-red-lamp {fig=f5-02-red-lamp-text width=1}
Hai dòng cho cùng một đèn đỏ. Dòng tốt có đầu vào, có cái nhận được và cái mong muốn, và nhìn một lần là thấy chỗ khác nhau.
:::

## Đèn xanh nghĩa là gì {#sec:tst-green}

::: law law:tst-green-is-weak (Đèn xanh nói rất ít) {evidence=lab:tst-hunt-eight-bugs lean="none: một quy tắc về điều mà phép so sánh có thể cho biết, minh hoạ trên tám chương trình"}
Đèn xanh cho biết chương trình đúng với đầu vào này, trong phạm vi mà bài kiểm thử so sánh. Nó không cho biết gì về một đầu vào đi lối khác trong chương trình. Đèn đỏ cho biết có cái gì đó sai: chương trình, hoặc đáp án mong muốn.
:::

Đây là một loại hiểu biết hơi lạ, và bạn đã gặp nó trong phòng thí nghiệm. Một con thiên nga đen đủ để bác bỏ câu "mọi thiên nga đều trắng", còn một nghìn con trắng không chứng minh được câu ấy. Vậy giá trị của một bài kiểm thử nằm ở cái đèn đỏ mà nó có thể bật lên. Trước khi viết một bài, hãy hỏi: phải hỏng cái gì thì đèn mới đỏ? Nếu không nghĩ ra gì, thì đó chỉ là thêm một lần thử với nước.

Và đừng quên phần cuối của quy tắc trên. Đôi khi chính người cầm bút chì sai. Khi đèn đỏ, hãy đếm lại trước khi sửa chương trình.

::: figure fig:tst-check-which {fig=f5-02-check-which-test width=1}
Hình cho phần tự kiểm tra: bản sao thứ chín với lỗi thứ chín, và bốn bài kiểm thử để chọn.
:::

::: check chk:eight-green-lamps
1. Bản sao trong @fig:tst-check-which cộng hai chữ số của một con số với nhau. Trong bốn bài kiểm thử, bài nào có đèn đỏ, và nó nhận được gì?
2. `NaCl` làm lộ những lỗi nào trong tám lỗi, còn `C6H12O6` làm lộ những lỗi nào?
3. Một người bạn kiểm thử chương trình đổi gam ra mol. Bài kiểm thử duy nhất của bạn ấy là: 0 g cho 0 mol. Hãy nêu hai lỗi mà bài này không thấy được.
4. Đèn đỏ với `Al2(SO4)3`. Chương trình được O 12, còn người bạn đã viết O 7. Ai sai, và số 7 từ đâu ra?
:::
