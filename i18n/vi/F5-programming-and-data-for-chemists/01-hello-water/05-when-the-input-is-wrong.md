---
title: Khi đầu vào sai
source: content/F5-programming-and-data-for-chemists/01-hello-water/05-when-the-input-is-wrong.md
source_hash: d8b927f7
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, công thức nào cũng đúng. Trong kho hoá chất thì không như vậy. Có người gõ `NaCL` vì ngón tay giữ phím hơi lâu, có người quên một dấu ngoặc, và có người viết `Water`, vì đó là nước. Chương trình nên làm gì?

Câu trả lời tệ nhất là một con số. Với `NaCL`, một chương trình cẩu thả có thể lấy N, a, C và L, không thấy L trong bảng của mình, cộng 0 cho nó rồi in ra khối lượng của một thứ gì đó. Tệ thứ nhì là mỗi một từ "error" (lỗi).

## Một câu có ích {#sec:hlo-messages}

Hãy đặt mình vào phía bên kia. Tối qua bạn đã gõ 200 cái nhãn, và bây giờ màn hình nói "invalid input" (đầu vào không hợp lệ). Nhãn nào trong số 200? Và nó sai ở đâu? @fig:hlo-three-messages cho thấy ba thông báo về cùng một lỗi.

::: figure fig:hlo-three-messages {fig=f5-01-three-messages width=1}
Ba thông báo cho đầu vào `NaCL`, và những gì mỗi thông báo cho biết: đã gặp gì, ở đâu, và đáng lẽ phải là gì.
:::

Một thông báo tốt thì ngắn, và nó theo vài quy tắc. Các quy tắc ấy như nhau cho một công thức, một tệp hay một máy đo, và cả cuốn sách này giữ chúng.

::: algorithm alg:hlo-error (Trong một thông báo cần có gì)
1. Nói đã gặp *cái gì*, đúng từng chữ, đặt trong dấu ngoặc kép.
2. Nói *ở đâu*, và đếm từ 1, như người ta vẫn đếm.
3. Nói ở chỗ ấy đáng lẽ *phải có gì*.
4. Nếu bạn đoán được ý người gõ, hãy nói điều đó dưới dạng câu hỏi. Đừng bao giờ âm thầm sửa đầu vào.
5. Sau một lỗi thì không in kết quả nào.
:::

::: example ex:hlo-messages (Ba đầu vào hỏng)
Hãy lấy ngón tay dò từng dòng chữ, từ bên trái, và dừng ở kí tự đầu tiên không thể nào đúng.

Trong `NaCL`, ba kí tự đầu không có vấn đề gì. Na là một nguyên tố, C cũng vậy. Ở vị trí 4 có chữ L, chữ hoa, vậy một kí hiệu mới bắt đầu ở đó. Không nguyên tố nào có kí hiệu ấy. Trong `Ca(OH2`, xét từng kí tự thì kí tự nào cũng ổn. Đến cuối mới lộ ra chuyện, khi trên chồng còn thừa một danh sách. Nhưng vị trí có ích cho bạn không phải là chỗ cuối. Đó là vị trí 3, nơi dấu ngoặc được mở. Trong `Water`, kí hiệu đầu tiên sẽ là `Wa`, mà không có nguyên tố nào như thế.

Chương trình nói điều đó như sau:

```text
NaCL cannot be read: position 4: found "L", which is no element; did you mean "NaCl"?
Ca(OH2 cannot be read: position 3: this bracket is never closed
Water cannot be read: position 1: found "Wa", which is no element
```

Dòng đầu nói rằng: không đọc được `NaCL`; ở vị trí 4 có "L", không phải là nguyên tố; có phải bạn định viết "NaCl"? Dòng thứ hai nói rằng dấu ngoặc ở vị trí 3 không bao giờ được đóng lại. Dòng thứ ba nói rằng "Wa" ở vị trí 1 không phải là nguyên tố.

Với `Water`, chương trình không hỏi gì thêm. Ở đây nó cũng thử một thay đổi nhỏ, nhưng `WAter` cũng không đọc được, nên nó im lặng.
:::

::: figure fig:hlo-finger {fig=f5-01-finger-at-the-fault width=1}
Ngón tay đặt ở chỗ đầu tiên không thể đúng. Mọi thứ đứng trước đó đều đọc được trôi chảy.
:::

Vì sao ở nửa sau của thông báo lại có `NaCl`, và vì sao là một câu hỏi? Chương trình thử một thay đổi nhỏ: nó đổi chữ cái ở chỗ sai thành chữ thường hoặc chữ hoa. Nếu sau đó đọc được cả công thức thì nó đưa kết quả ấy ra. Nó không biết bạn định viết gì. Với `CO` mà bạn gõ thành chữ o thường, nó sẽ im lặng, vì `Co` là một công thức đúng và chẳng có lỗi nào để tìm.

::: figure fig:hlo-ask-back {fig=f5-01-ask-back width=1}
Hai cách xử lí dở với một cái nhãn sai, và một cách tốt. Chỉ cách cuối cùng dẫn đến một cái nhãn được sửa.
:::

Cách đầu tiên trong @fig:hlo-ask-back rất hấp dẫn. Chương trình gần như chắc chắn, và con số sẽ đúng. Nhưng cái nhãn trong danh sách vẫn sai, và chương trình tiếp theo lại nhận đúng cái nhãn ấy. Mà "gần như chắc chắn" thì chưa đủ, khi cả `Co` lẫn `CO` đều có thể.

## Lỗi là một giá trị {#sec:hlo-error-value}

Làm sao một hàm báo cho bên đã gọi nó biết rằng nó không làm được việc? Trong Go, nó trả về hai thứ: kết quả, và một `error`. Nếu mọi chuyện suôn sẻ thì thứ thứ hai là `nil`, nghĩa là "ở đây không có gì". Bên gọi nhìn thứ thứ hai trước tiên:

```text
atoms, err := formula.Parse(text)
if err != nil {
```

Dấu `!=` nghĩa là "khác với". Vậy bạn đọc dòng thứ hai là "nếu có lỗi".

Trước khi `Parse` đọc một công thức, nó cho các kí tự đi qua hàm `fault`. Hàm này đi một lượt từ trái sang phải, trên đúng ba đường ray của hình đường sắt. Nhưng nó không lập danh sách nào. Nó chỉ tìm chỗ đầu tiên không thể đúng. Đây là phần dành cho kí hiệu:

```go file=examples/F5/formula/fault.go region=symbol
// faultInSymbol looks at the symbol at place i and at the number behind it.
func faultInSymbol(signs []rune, i int) (int, error) {
    name, next := symbol(signs, i)
    if !isElement(name) {
        return i, fmt.Errorf("position %d: found %q, which is no element%s",
            i+1, name, hint(signs, i))
    }
    return faultInNumber(signs, next)
}
```

Đến đây mới cần đến bảng các nguyên tố lần đầu tiên. `fmt.Errorf` làm ra một lỗi từ một câu. Vào chỗ `%d` nó đặt một số nguyên, vào chỗ `%q` một xâu trong dấu ngoặc kép, và vào chỗ `%s` một xâu để nguyên như vậy. Thứ đầu tiên trong ba thứ là `i+1` chứ không phải `i`, vì chương trình đếm từ 0 còn bạn đếm từ 1. Hàm `hint` tạo ra câu hỏi ở cuối, hoặc không tạo ra gì.

Còn đây là phần dành cho dấu đóng ngoặc:

```go file=examples/F5/formula/fault.go region=close
// faultAtClose looks at a closing bracket. Opened has the places of the open ones.
func faultAtClose(place int, opened []int, empty bool) error {
    if len(opened) == 0 {
        return fmt.Errorf("position %d: found %q, but no bracket is open", place, ")")
    }
    if empty {
        return fmt.Errorf("position %d: found %q, but nothing stands in this bracket", place, ")")
    }
    return nil
}
```

Nó bắt hai lỗi: dấu đóng ngoặc khi không có ngoặc nào đang mở, và cặp ngoặc bên trong chẳng có gì. Slice `opened` lại là một chồng. Mỗi dấu mở ngoặc đặt vị trí của mình lên đó, và mỗi dấu đóng ngoặc lấy đi một vị trí. Thứ còn nằm lại lúc cuối là dấu ngoặc không bao giờ được đóng, và chồng ấy biết nó ở đâu.

Chương trình đầy đủ có mười bảy thông báo kiểu này, mười sáu trong tệp `examples/F5/formula/fault.go` và một trong `Parse`. Chừng đó chữ còn nhiều hơn chính bộ phân tích cú pháp. Chuyện ấy thường gặp. Con đường đúng thì ngắn, còn nhiều kiểu sai mới chiếm chỗ.

## Từ nguyên tử đến khối lượng {#sec:hlo-mass}

Bước cuối là bước dễ nhất. Với mỗi nguyên tố, lấy khối lượng của nó bao nhiêu lần thì map cho biết, rồi cộng lại. Các khối lượng là nguyên tử khối chuẩn ở dạng ngắn [@ciaaw2026], như trong @def:awt-standard.

```go file=examples/F5/formula/formula.go region=mass
// Mass adds the masses of all atoms, in g/mol. It goes through the elements in the order
// of the periodic table, so that the same atoms always give the same sum.
func Mass(atoms map[string]int) (float64, error) {
    for name := range atoms {
        if !isElement(name) {
            return 0, fmt.Errorf("%q is no element", name)
        }
    }
    mass := 0.0
    for _, name := range Symbols {
        n := atoms[name]
        if n > 0 && weight[name] == 0 { // technetium, for example: all its atoms decay
            return 0, fmt.Errorf("%s has no standard atomic weight", name)
        }
        mass = mass + float64(n)*weight[name]
    }
    return mass, nil
}
```

Đây chính là chỗ mà sự dễ dãi của map gây hại. Nếu bạn hỏi `weight` một cái tên nó không có, nó trả lời 0, và tổng cứ thế mà nhỏ đi. Vì vậy hàm hỏi trước đã. Nó cũng dừng lại ở technetium (tecneti), nguyên tố không có nguyên tử khối chuẩn vì mọi nguyên tử của nó đều phân rã.

Vì sao trong một phép cộng, thứ tự của các nguyên tố lại quan trọng? Trong đại số thì không. Trong máy tính, một `float64` có chỗ cho khoảng 16 chữ số, và sau mỗi bước máy làm tròn ở đó. Đổi thứ tự thì chữ số cuối cùng có thể khác đi. Hãy cộng $\ce{Ca(OH)2}$ trên máy tính, và bạn có thể nhận được thế này:

```text
74.09200000000001
```

Số 1 ở cuối không phải là hoá học. Nó sinh ra từ việc làm tròn trong máy. Chúng ta in ba chữ số thập phân bằng `fmt.Printf`, trong đó `%.3f` nghĩa là "một số có ba chữ số sau dấu thập phân", và chữ số lạc loài kia biến mất. Chúng ta in ba chữ số để bạn so được hai tổng với nhau, chứ không phải vì chữ số cuối đã biết chắc. Nguyên tử khối của calcium còn để ngỏ 0,004, và riêng chừng ấy đã làm cho chữ số thập phân thứ ba của khối lượng thành đáng ngờ (@sec:awt-molar-mass-line).

Bây giờ mọi thứ ráp lại với nhau. Một danh sách bốn cái nhãn, một vòng lặp, hai lần hỏi xem có lỗi không:

```go file=examples/F5/cmd/01-mass/main.go region=list
texts := []string{"H2O", "Ca(OH)2", "CuSO4·5H2O", "NaCL"}
for _, text := range texts {
    atoms, err := formula.Parse(text)
    if err != nil {
        fmt.Println(text, "cannot be read:", err)
        continue
    }
    mass, err := formula.Mass(atoms)
    if err != nil {
        fmt.Println(text, "cannot be weighed:", err)
        continue
    }
    fmt.Printf("%s %.3f g/mol %v\n", text, mass, atoms)
}
```

`continue` nghĩa là: cái này xong rồi, sang cái tiếp theo. Nhờ vậy, một cái nhãn hỏng không chặn đường ba cái kia. Ở dòng cuối, `%v` in một giá trị thuộc bất cứ kiểu nào, ở đây là map, còn `\n` kết thúc dòng.

```text
$ go run ./F5/cmd/01-mass
H2O 18.015 g/mol map[H:2 O:1]
Ca(OH)2 74.092 g/mol map[Ca:1 H:2 O:2]
CuSO4·5H2O 249.677 g/mol map[Cu:1 H:10 O:9 S:1]
NaCL cannot be read: position 4: found "L", which is no element; did you mean "NaCl"?
```

Hãy so với chương trình đầu tiên. Khối lượng của nước không thay đổi. Nhưng bây giờ số 2 đến từ công thức, chứ không phải từ bạn.

## Điều mà chương trình không biết {#sec:hlo-no-chemistry}

Hãy gõ `He(LiNe)2`, và chương trình in ra 58,243 g/mol. Nó không hề chớp mắt. Chẳng có chất nào như vậy, và cũng không mong gì có, vì helium (heli) và neon không tạo liên kết với lithium (liti) trong bất kì cái lọ nào.

::: figure fig:hlo-program-sees {fig=f5-01-error-program-sees width=1}
Điều nhiều người nghĩ về chương trình, và điều nó thật sự làm.
:::

::: misconception mis:hlo-it-knows (Máy tính biết tôi muốn nói gì)
*Ý nghĩ:* chương trình hiểu rằng OH là một nhóm, rằng số 2 thuộc về nhóm ấy và rằng một công thức phải có nghĩa. Nếu tôi viết sai một chút, nó sẽ biết tôi muốn gì.

*Sự thật:* nó làm theo những quy tắc có người đã viết ra, ngoài ra không có gì khác (@sec:hlo-no-chemistry). Roy Pea quan sát những người mới học, từ tiểu học đến đại học, và ông thấy cùng những loại lỗi ấy trong các ngôn ngữ máy tính khác nhau. Ông cho rằng chúng bắt nguồn từ một ý nghĩ: đâu đó trong ngôn ngữ có một trí óc giấu mặt, hiểu được người viết muốn nói gì [@pea1986].

Hãy chơi bài thực hành của chương này một lần trong vai người giữ quy tắc, và bạn sẽ cảm thấy chỗ khác nhau. Bạn không được gấp đôi oxygen vì bạn *biết* điều đó. Bạn chỉ được làm khi quy tắc 6 bảo bạn làm.
:::

Đó có phải là một điểm yếu không? Có, và đó cũng là điểm mạnh. Người đã gõ 199 cái nhãn thì mệt, và đọc ra điều mình chờ đợi. Chương trình đọc cái nhãn cuối cùng giống hệt cái đầu tiên. Nó giỏi ở chỗ bạn kém, và bạn giỏi ở chỗ nó không làm được. Hãy giao quy tắc cho nó, và giữ phần ý nghĩa cho mình.

::: figure fig:hlo-check-message {fig=f5-01-check-message width=1}
Dùng cho phần tự kiểm tra: bốn chương trình trả lời cùng một cái nhãn sai.
:::

::: check chk:when-the-input-is-wrong
1. Xếp bốn câu trả lời trong @fig:hlo-check-message từ tệ nhất đến tốt nhất. Vì sao câu tệ nhất còn tệ hơn "error 22" (lỗi 22)?
2. Chương trình của chúng ta sẽ nói gì với `Oh`, với `CaOH)2` và với `[Co(NH3)6]Cl3`? Với mỗi dòng chữ, hãy nói nó gặp gì và ở vị trí nào.
3. Trong một danh sách có `NO`, mà người viết định nói nobelium, nguyên tố có kí hiệu No. Chương trình của chúng ta có giúp được không? Bạn cần gì để tìm ra lỗi như vậy?
4. Hàm `Mass` báo lỗi với technetium. Một đồng nghiệp muốn nó trả về 0, "để danh sách chạy được đến cuối". Bạn nói gì?
:::
