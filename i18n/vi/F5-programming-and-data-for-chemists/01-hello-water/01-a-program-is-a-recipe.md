---
title: Chương trình là một công thức nấu ăn
source: content/F5-programming-and-data-for-chemists/01-hello-water/01-a-program-is-a-recipe.md
source_hash: 9e21ab02
translator: agent:vi-2026-12
reviewed_by: ""
---

Những người học một ngôn ngữ máy tính mới có một tục lệ lâu đời. Chương trình đầu tiên in ra mấy chữ "hello, world" (xin chào, thế giới), và chỉ thế thôi. Tục lệ ấy bắt nguồn từ một tài liệu về ngôn ngữ B do Brian Kernighan viết năm 1972, rồi trở nên nổi tiếng nhờ cuốn sách của ông về ngôn ngữ C [@wikipediahelloworld2026]. Chúng ta giữ tục lệ và đổi lời chào. Chương trình đầu tiên của chúng ta chào nước, và nó nói cho ta một điều có thể kiểm tra.

## Năm dòng cho nước {#sec:hlo-five-lines}

Một người bạn phải tính khối lượng mol của nước, và chỉ biết làm đúng theo tấm thẻ mà bạn đưa. Bạn sẽ viết gì lên thẻ? Có lẽ là thế này: chất là nước. Hydrogen có 1,008. Oxygen có 15,999. Lấy hai lần hydrogen rồi cộng với oxygen. Ghi kết quả ra. Người nấu ăn gọi đó là công thức nấu ăn, còn ở đây nó chính là một chương trình. @fig:hlo-five-lines đặt năm câu ấy cạnh năm dòng nói cùng một điều bằng Go.

::: figure fig:hlo-five-lines {fig=f5-01-five-lines width=1}
Công thức nấu ăn bằng lời và bằng Go, từng dòng một. Dấu `:=` có nghĩa là: đặt thứ ở bên phải vào một cái hộp, và viết cái tên ở bên trái lên hộp.
:::

Đây là toàn bộ chương trình. Ba dòng đầu gần như giống nhau trong mọi chương trình của chương này.

```go file=examples/F5/cmd/01-water/main.go region=whole
package main

import "fmt"

func main() {
    name := "H2O"
    hydrogen := 1.008
    oxygen := 15.999
    mass := 2*hydrogen + oxygen
    fmt.Println(name, mass, "g/mol")
}
```

Dòng `package main` nói rằng đây là một chương trình có thể khởi động. Với `import "fmt"`, bạn lấy về một hộp dụng cụ do người khác viết sẵn, ở đây là dụng cụ để in. Phần việc nằm giữa hai dấu ngoặc nhọn sau `func main()`, và máy tính làm từ trên xuống dưới. Dấu sao là dấu nhân. `Println` in những gì đứng trong ngoặc của nó, cách nhau bằng một dấu cách, rồi xuống dòng. Các tên trong mã được giữ bằng tiếng Anh, như ở hầu hết các chương trình trên thế giới: *name* là tên, *mass* là khối lượng.

Cả chương trình nằm trong thư mục `examples/F5/cmd/01-water` thuộc kho mã của cuốn sách này. Muốn chạy nó, bạn cần bộ công cụ Go, vốn miễn phí, và một cửa sổ để gõ lệnh. Trang dành cho người mới bắt đầu chỉ cách làm cả hai [@gostart2026]. Vào thư mục `examples` và gõ dòng đầu. Dòng thứ hai là câu trả lời:

```text
$ go run ./F5/cmd/01-water
H2O 18.015 g/mol
```

Go viết phần thập phân sau dấu chấm. Trong mã và trong kết quả in ra, chúng tôi giữ dấu chấm ấy; trong lời văn, chúng tôi viết dấu phẩy.

::: example ex:hlo-water (Lần chạy đầu tiên, kiểm tra bằng tay)
Chương trình nói 18,015. Bạn có nên tin không? Hãy làm trên giấy: $2 \times 1{,}008 = 2{,}016$, và $2{,}016 + 15{,}999 = 18{,}015$. Hai kết quả khớp nhau.

Với nước, kiểm tra như vậy trông hơi thừa. Dù sao cũng hãy giữ thói quen ấy. Bây giờ bạn biết rằng chương trình nhân và cộng theo đúng thứ tự mà bạn muốn. Khi công thức có bốn mươi nguyên tử, bạn sẽ cần biết điều đó.
:::

Từ dòng chữ bạn viết đến dòng chữ hiện ra, chuyện gì xảy ra ở giữa? @fig:hlo-from-text cho thấy điều đó. Bộ xử lí trong máy tính của bạn không hiểu Go. Có một chương trình thứ hai, gọi là *trình biên dịch* (compiler), đọc văn bản của bạn, đối chiếu với các quy tắc của ngôn ngữ, rồi biến nó thành những con số mà máy làm theo được. Lệnh `go run` làm cả hai việc: nó gọi trình biên dịch, rồi khởi động thứ vừa nhận được.

::: figure fig:hlo-from-text {fig=f5-01-from-text-to-run width=1}
Từ văn bản đến một dòng trên màn hình. Nếu có quy tắc nào của ngôn ngữ bị vi phạm, trình biên dịch dừng ở đây và báo cho bạn. Khi đó không có gì chạy cả.
:::

## Sửa nó {#sec:hlo-change-it}

Muốn hiểu một chương trình, cách tốt nhất là sửa nó một chút, và nói trước điều gì sẽ xảy ra. Hãy lấy carbon dioxide (cacbon đioxit). Những dòng nào phải đổi? Dòng tên, một trong hai khối lượng, và phép cộng. Phần còn lại giữ nguyên. @fig:hlo-change đặt hai chương trình cạnh nhau.

::: figure fig:hlo-change {fig=f5-01-change-one-number width=1}
Từ nước sang carbon dioxide. Chỉ những kí tự được tô màu là mới. Chương trình in ra 44,009 g/mol.
:::

Trước khi chạy, hãy tính: $12{,}011 + 2 \times 15{,}999 = 44{,}009$. Chương trình in ra `CO2 44.009 g/mol`. Hãy để ý rằng cái tên `hydrogen` phải bỏ đi. Nếu hộp vẫn mang tên `hydrogen` mà bên trong là `12.011` thì chương trình vẫn chạy tốt. Trình biên dịch không bận tâm. Người đọc nó sau này thì có, và người đó thường là chính bạn.

## Cái hộp có tên {#sec:hlo-box}

Cái hộp có tên gọi là *biến* (variable), vì sau này bạn có thể đặt thứ khác vào đó. Trong Go, mỗi hộp có một *kiểu*, và kiểu thì không bao giờ đổi. @fig:hlo-box vẽ ba hộp như vậy.

::: figure fig:hlo-box {fig=f5-01-box-with-a-name width=1}
Ba hộp thuộc ba kiểu. Số có phần thập phân là `float64`, số nguyên là `int`, chữ là `string`.
:::

Bạn không bắt buộc phải nói kiểu. Go nhìn vào thứ đầu tiên bạn đặt vào hộp: `n := 2` tạo ra một `int`, `oxygen := 15.999` tạo ra một `float64`, và `text := "H2O"` tạo ra một `string`. Sách tin học gọi `string` là *xâu kí tự*, nghĩa là các kí tự nối nhau thành hàng. Muốn tạo hộp mới, bạn viết `:=`. Muốn đặt thứ khác vào hộp đã có, bạn chỉ viết `=`.

Dòng sau đây trông lạ khi bạn gặp nó lần đầu:

```text
n = n + 1
```

Nếu là phương trình thì nó vô nghĩa, vì không có số nào lớn hơn chính mình một đơn vị. Nhưng đây không phải là phương trình. Đây là một lệnh, và bạn đọc nó từ phải sang trái: lấy thứ trong hộp `n`, cộng 1, rồi đặt kết quả trở lại hộp `n`. Nếu lúc trước trong hộp là 2 thì bây giờ là 3.

::: pitfall pit:hlo-whole-numbers (Bảy chia hai)
`7/2` bằng bao nhiêu? Trong Go, nó bằng 3. Cả hai số đều thuộc kiểu `int`, nên kết quả cũng là `int`, và phần sau dấu thập phân bị bỏ đi. Bản đặc tả của ngôn ngữ quy định như vậy [@gospec2026]. Hãy viết `7.0/2`, và bạn được 3,5.

Không có thông báo nào nhắc bạn. Nhà hoá học nào chia 7 g cho 2 mL theo cách này sẽ được một khối lượng riêng sai mất một phần bảy. Trong cuốn sách này, khối lượng, thể tích và thời gian là `float64`. Chỉ những thứ đếm được mới là `int`: nguyên tử, kí tự, bước.
:::

Hai kiểu này không tự trộn với nhau. Nếu `atoms` là `int` và `oxygen` là `float64` thì `atoms*oxygen` bị từ chối. Bạn phải nói rõ là mình cố ý: `float64(atoms)*oxygen`. Một con số viết thẳng ra, như số 2 trong phép tính của chúng ta, không nằm trong hộp nào và chưa có kiểu, nên nó tự theo kiểu của số bên cạnh.

## Làm hỏng nó {#sec:hlo-break-it}

Một chương trình hỏng dạy bạn nhiều hơn một chương trình tốt, miễn là bạn cố ý làm hỏng nó. Chúng tôi đã làm hỏng chương trình của mình ba lần. Mỗi lần, hãy đoán trước chuyện gì xảy ra rồi hãy đọc tiếp.

*Thứ nhất, thiếu một dòng.* Chúng tôi bỏ dòng ghi khối lượng của oxygen. Trình biên dịch dừng lại và báo rằng nó không biết `oxygen` là gì:

```text
a/main.go:8:23: undefined: oxygen
```

Chúng tôi giữ các bản hỏng trong hai thư mục `a` và `b`. Trình biên dịch nêu tên tệp, số của dòng và vị trí trong dòng, rồi nói thứ mà nó không tìm thấy. Không có gì được in ra, không có khối lượng nào, dù chỉ một nửa.

*Thứ hai, một cái hộp không ai dùng.* Chúng tôi viết thêm dòng `carbon := 12.011` mà không dùng nó ở đâu cả. Trình biên dịch nói `carbon` đã được khai báo nhưng không được dùng:

```text
b/main.go:9:2: declared and not used: carbon
```

Đó có phải là lỗi không? Chương trình vẫn có thể chạy. Nhưng một cái hộp được đổ đầy rồi không bao giờ mở ra thường là dấu hiệu cho thấy bạn viết tên này mà nghĩ đến tên khác. Vì thế Go không cho qua.

*Thứ ba, chúng tôi quên số 2.* Dòng thứ tư bây giờ là `mass := hydrogen + oxygen`:

```text
H2O 17.007 g/mol
```

Lần này mới nguy hiểm. Không có thông báo, không có dòng chữ đỏ, chỉ có một con số với ba chữ số thập phân gọn gàng bên cạnh công thức của nước. Trình biên dịch biết các quy tắc của Go. Nó không hề biết nước là gì. Phép cộng ấy có đúng là phép cộng cần làm hay không, đó là phần việc của bạn.

::: figure fig:hlo-check-prints {fig=f5-01-check-what-prints width=1}
Dùng cho phần tự kiểm tra: bốn chương trình ngắn. Chữ đứng trong dấu ngoặc kép. Với hai xâu, dấu `+` viết xâu thứ hai nối vào sau xâu thứ nhất.
:::

::: check chk:a-program-is-a-recipe
1. Mỗi chương trình trong @fig:hlo-check-prints in ra gì?
2. Với methane (metan), $\ce{CH4}$, bạn sẽ đổi những dòng nào của chương trình đầu tiên, và kết quả là bao nhiêu?
3. Một người bạn viết `atoms := 2` và `hydrogen := 1.008`, rồi viết `mass := atoms * hydrogen`. Trình biên dịch từ chối. Hai cái hộp thuộc kiểu nào, và người bạn ấy phải sửa dòng này thế nào?
4. Trình biên dịch không tìm thấy lỗi nào trong một chương trình. Bây giờ bạn biết được điều gì, và chưa biết điều gì?
:::

Chương trình của chúng ta chỉ biết công thức của nước như một dòng chữ để in. Số 2 trong phép cộng là do bạn đưa vào. Tiếp theo, chương trình phải tự tìm ra số ấy.
