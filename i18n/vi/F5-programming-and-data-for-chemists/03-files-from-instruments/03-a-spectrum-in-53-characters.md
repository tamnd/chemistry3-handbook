---
title: Một phổ trong 53 kí tự
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/03-a-spectrum-in-53-characters.md
source_hash: 41772862
translator: agent:vi-2026-12
reviewed_by: ""
---

Lần đo enzyme đến với chúng ta dưới dạng một bảng mà người đọc được. Nhiều phổ mặc bộ quần áo khác. Mở một tệp như thế, bạn thấy vài dòng có tên, rồi đến một thứ trông như sau:

```text
599.860@VKT%TLkj%J%KLJ%njKjL%kL%jJULJ%kLK1%lLMNPNPRLJ0QTOJ1P
```

Đây không phải là mật mã, và cũng chẳng có gì bị hỏng. Nó là một đoạn phổ có 53 số đo. Đến cuối mục này, bạn sẽ đọc được nó bằng bút chì.

## Một tệp tự nói mình là gì {#sec:fil-jcamp}

Vào những năm 1980, mỗi hãng làm thiết bị có loại tệp của riêng mình. Phổ của phòng thí nghiệm này không mở được ở phòng thí nghiệm kia. Năm 1988, McDonald và Wilks mô tả một dạng tệp mà chương trình nào cũng đọc được và người nào cũng xem được, trong đó chỉ có những kí tự thông thường [@mcdonald1988]. Nó tên là **JCAMP-DX**, theo tên uỷ ban đã lập ra nó, và đến nay nhiều chương trình của các thiết bị vẫn ghi được dạng này.

Phần thứ nhất của một tệp như thế là một danh sách tên. Tên nào cũng bắt đầu bằng hai dấu `##` và kết thúc bằng `=`, và thứ đứng sau là giá trị.

::: figure fig:fil-jcamp-head {fig=f5-03-jcamp-head width=1}
Một tệp nhỏ theo dạng JCAMP-DX. Các con số là ví dụ thử của bản tiêu chuẩn. Tiêu đề, chủ sở hữu và đơn vị của x là của chúng tôi.
:::

Một số tên là dành cho người: tiêu đề, nguồn gốc, chủ sở hữu. Những tên khác là dành cho chương trình, và bây giờ chúng mới là những tên quan trọng. `XUNITS` và `YUNITS` cho biết đơn vị. `FIRSTX`, `LASTX` và `NPOINTS` cho biết các số đo bắt đầu ở đâu, kết thúc ở đâu và có bao nhiêu số. Nhờ vậy không ai phải ghi 53 vị trí x vào tệp. Chúng cách đều nhau, và bạn tính được từng vị trí. Những chiếc cọc rào ở @eq:fil-lines trở lại:
$$ \Delta x = \frac{x_\text{cuối} - x_\text{đầu}}{N - 1} = \frac{\qty{700.158}{} - \qty{599.860}{}}{52} = \qty{1.92881}{}. $$ {#eq:fil-step-x}

Còn `YFACTOR` là số phải nhân vào mỗi y. Trong tệp chỉ có số nguyên, vì số nguyên thì ngắn. Ở đây hệ số là 0,001, nên số nguyên 128 có nghĩa là độ hấp thụ 0,128. Quên hệ số này thì phổ của bạn cao gấp một nghìn lần. Hình dạng của nó vẫn đúng, và chính vì vậy lỗi này rất dễ bị bỏ qua.

## Ba cách để bớt kí tự {#sec:fil-packing}

Bây giờ đến dòng nén. Các con số trong đó bắt đầu bằng 0, 0, 0, 0, 2, 4, 4, 4, 7, 5, 4, 4, 5. Viết ra với một dấu cách ở giữa, cả 53 số cần 139 kí tự. Cách nén dùng ba ý.

1. **Không dấu cách.** Chữ số đầu của một con số được viết thành chữ cái, và chữ cái ấy đồng thời nói "ở đây bắt đầu một con số mới". `A` là 1, `B` là 2, cứ thế đến `I` là 9, còn `@` là 0. Vậy `A02` là 102. Chữ thường là số âm: `a02` là −102.
2. **Ghi bước thay cho giá trị.** Trong một phổ, số đo nào cũng gần với số đo kế bên. Vậy chỉ cần ghi bước từ số này sang số sau. Chữ số đầu của bước dùng một bộ chữ cái khác: `J` đến `R` cho 1 đến 9, `j` đến `r` cho −1 đến −9, và `%` cho 0. Vậy `K5` nghĩa là "hơn số trước 25".
3. **Đếm những gì lặp lại.** Nếu cùng một bước cứ trở lại mãi, hãy ghi nó một lần, rồi ghi bao nhiêu lần. `S` là 1, `T` là 2, đến `Z` là 8, và `s` là 9. Lần đầu cũng được tính: `T` nghĩa là "tất cả hai lần", tức chỉ thêm *một* lần nữa.

::: figure fig:fil-packed-line {fig=f5-03-packed-line width=1}
Các dấu trong một dòng nén. Dấu đầu tiên của một mẩu nói mẩu ấy là gì, và các chữ số đứng sau thuộc về chính con số đó.
:::

::: example ex:fil-unpack (Mở một dòng ngắn bằng tay)
Hãy đọc `A02K5J2%j1TL`.

Trước hết, cắt nó thành từng mẩu. Một mẩu bắt đầu ở mỗi dấu không phải là chữ số: `A02`, `K5`, `J2`, `%`, `j1`, `T`, `L`. Rồi đi qua từng mẩu:

| Mẩu | Nó nói | Số đo |
| ---- | ---- | ---- |
| `A02` | giá trị 102 | 102 |
| `K5` | bước +25 | 127 |
| `J2` | bước +12 | 139 |
| `%` | bước 0 | 139 |
| `j1` | bước −11 | 128 |
| `T` | bước vừa rồi, tất cả hai lần | 117 |
| `L` | bước +3 | 120 |

Bảy số đo ra từ mười hai kí tự. Cái bẫy là chữ `T`. Nếu bạn đi thêm hai bước −11 chứ không phải một, bạn thừa ra một số đo, và mọi số phía sau đều quá thấp.
:::

::: figure fig:fil-unpack-by-hand {fig=f5-03-unpack-by-hand width=1 interactive=unpack-by-hand}
Dòng ở @ex:fil-unpack, từng mẩu một. Trên trang web, bạn chọn một trong ba dòng rồi đi qua nó.
:::

Hãy làm một lần bằng bút chì trước khi xem chương trình. Đó là một trò chơi nhỏ có bảy nước đi.

Trong Go, các mẩu là một slice, và mỗi mẩu biết đoạn chữ, loại và con số của nó. Rồi chương trình làm đúng những gì bạn đã làm:

```go file=examples/F5/table/pack.go region=unpack
// Unpack gives the values of one packed line. The line begins behind the place x.
func Unpack(line string) ([]int, error) {
    pieces, err := Pieces(line)
    if err != nil {
        return nil, err
    }
    values, y, step := []int{}, 0, 0
    for _, p := range pieces {
        times := 1
        switch p.Kind {
        case "value":
            y, step = p.Number, 0
        case "step":
            step = p.Number
        case "count": // it counts the piece before it, which was made once already
            times = p.Number - 1
        }
        for range times {
            y = y + step
            values = append(values, y)
        }
    }
    return values, nil
}
```

Chữ `switch` chọn một trong nhiều trường hợp. Nó ngắn hơn một chuỗi `if` và `else if`. Dòng `times = p.Number - 1` là cái bẫy của chúng ta: một bước đã đi rồi, lúc đọc mẩu trước. Vòng lặp `for range times` làm một việc đúng số lần mà con số nói, và nó không cần biến đếm.

## Vì sao các bước lại ngắn {#sec:fil-differences}

Ghi bước thì được lợi gì? Hãy nhìn vào phổ. Các số đo đi từ 0 lên đến 128, nên nhiều số cần hai hoặc ba chữ số. Các bước đi từ −5 đến 21, và gần như bước nào cũng chỉ cần một chữ số.

::: figure fig:fil-differences-are-small {fig=f5-03-differences-are-small width=1}
Ở trên là 53 số đo, ở dưới là 52 bước giữa chúng, cùng đơn vị. Một bước cần ít chữ số hơn một số đo.
:::

::: derivation der:fil-differences (Không mất gì cả, và số cuối dùng để kiểm tra) {lean="none: một tổng trong đó mọi số hạng triệt tiêu, chỉ còn hai"}
Gọi các số đo là $y_1, y_2, \dots, y_N$, và các bước là $d_k = y_k - y_{k-1}$, với $k$ từ 2 đến $N$.

1. Lấy số đo đầu tiên rồi cộng mọi bước cho đến vị trí $n$:
$$ y_1 + d_2 + d_3 + \dots + d_n = y_1 + (y_2 - y_1) + (y_3 - y_2) + \dots + (y_n - y_{n-1}). $$
2. Mỗi số đo ở giữa xuất hiện hai lần, một lần với dấu cộng và một lần với dấu trừ. Chúng triệt tiêu nhau, và chỉ số cuối cùng còn lại:
$$ y_n = y_1 + \sum_{k=2}^{n} d_k. $$ {#eq:fil-sum-of-steps}

Vậy từ các bước ta tìm lại được mọi số đo. Các con số là số nguyên, và không có gì bị làm tròn.

3. Bây giờ giả sử một bước sai một lượng $e$. Theo @eq:fil-sum-of-steps, mọi số đo từ chỗ ấy trở đi đều sai đúng $e$, và số cuối cùng $y_N$ cũng vậy. Nếu ở cuối tệp có ghi $y_N$ phải là bao nhiêu, bước sai sẽ bị phát hiện.
:::

Phổ bắt đầu bằng 0, và tổng mọi bước của nó là 128. Số đo cuối cùng là 128. Khớp.

::: figure fig:fil-size-of-four-forms {fig=f5-03-size-of-four-forms width=1}
Chính 53 số đo ấy dưới bốn dạng. Mỗi ý trong cách nén làm dòng ngắn lại, và dạng cuối cùng có số kí tự bằng số các số đo.
:::

Mỗi số đo một kí tự: đó là may mắn. Trong một phổ có những ngọn đồi rộng và ít nhiễu, các bước nhỏ. Khi có nhiều nhiễu, hoặc có những vạch nhọn, các bước dài bằng các số đo, và chẳng được lợi gì. Một bài tập ở cuối chương hỏi ranh giới nằm ở đâu.

## Đọc cả tệp {#sec:fil-whole-spectrum}

Đây là tệp ấy, như trong chương trình của chúng ta:

```go file=examples/F5/cmd/03-unpack/main.go region=standard
const standard = `##TITLE= the test example of the standard
##JCAMP-DX= 4.24
##DATA TYPE= INFRARED SPECTRUM
##ORIGIN= R. S. McDonald and P. A. Wilks, 1988
##OWNER= JCAMP
##XUNITS= 1/CM
##YUNITS= ABSORBANCE
##FIRSTX= 599.860
##LASTX= 700.158
##NPOINTS= 53
##FIRSTY= 0
##XFACTOR= 1.0
##YFACTOR= 0.001
##XYDATA= (X++(Y..Y))
599.860@VKT%TLkj%J%KLJ%njKjL%kL%jJULJ%kLK1%lLMNPNPRLJ0QTOJ1P
700.158A28
##END=
`
```

Dòng `XYDATA` nói cho chương trình đọc biết các con số được xếp ra sao: số đầu của một dòng là x, rồi đến các số đo y, bao nhiêu số cũng được miễn là vừa dòng. Dòng dữ liệu cuối cùng là `700.158A28`. Nó là một giá trị chứ không phải một bước. Lát nữa chúng ta sẽ nói đến nó.

Hàm `table.Read` nhìn dòng đầu tiên. Nếu dòng ấy bắt đầu bằng `##TITLE=`, tệp là một phổ. Kết quả vẫn là một bảng như trước, với hai cột `x` và `y`:

```go file=examples/F5/cmd/03-unpack/main.go region=run
    t, err := table.Read(strings.NewReader(standard))
    stopIf(err)
    x, err := t.Column("x")
    stopIf(err)
    y, err := t.Column("y")
    stopIf(err)
    last := len(y) - 1
    fmt.Println(len(y), "values")
    fmt.Printf("the first: x = %.3f, y = %.3f\n", x[0], y[0])
    fmt.Printf("the last:  x = %.3f, y = %.3f\n", x[last], y[last])
```

```text
$ go run ./F5/cmd/03-unpack
A02K5J2%j1TL
A02  value   102   [102]
K5   step     25   [102 127]
J2   step     12   [102 127 139]
%    step      0   [102 127 139 139]
j1   step    -11   [102 127 139 139 128]
T    count     2   [102 127 139 139 128 117]
L    step      3   [102 127 139 139 128 117 120]
53 values
the first: x = 599.860, y = 0.000
the last:  x = 700.158, y = 0.128
line 16: the check value is 128, but the values before it end with 109; a sign in line 15 is wrong or lost
```

Đầu tiên là dòng ngắn, từng mẩu một, để bạn so với nét bút chì của mình. Rồi đến phổ: 53 giá trị, đúng như `NPOINTS` đã hứa, và hai đầu đều ở đúng chỗ. Còn dòng cuối của kết quả in ra là gì?

## Một kí tự bị mất {#sec:fil-one-lost}

Chúng tôi bỏ một kí tự khỏi dòng nén, chữ số `1` trong `K1`. Mẩu ấy vốn là bước 21, bây giờ nó thành bước 2.

::: figure fig:fil-one-lost-character {fig=f5-03-one-lost-character width=1}
Một kí tự bị mất. Bên trái là trong dòng nén, bên phải là trong các con số viết thường, ở đó 35 thành 5. Trong dòng nén, mọi thứ sau chỗ ấy đều sai.
:::

Mọi số đo sau chỗ ấy bây giờ thấp hơn 19. Ở dạng thường, mất một chữ số chỉ làm hỏng một số đo, không động đến số nào khác. Đó là cái giá của việc nén. Dòng nén ngắn hơn, và cũng dễ bị thương hơn.

Ở đầu chương, bạn được hỏi hai điều: chỗ mất nào dễ sửa hơn, và chỗ mất nào bạn nhận ra. Với điều thứ nhất, đó là bảng viết thường. Còn điều thứ hai? Trong bảng viết thường, số 5 đứng yên ổn giữa hai số 38, và chỉ người nào nhìn mới tìm ra. Số các số đo trong cả hai tệp vẫn là 53. Tệp nén có một thứ mà tệp thường không có: con số ở cuối.

::: figure fig:fil-last-value-checks {fig=f5-03-last-value-checks width=1}
Dòng cuối nhắc lại số đo cuối cùng dưới dạng giá trị đầy đủ. Nếu các bước không dừng ở đó, đã mất một dấu, và chương trình nói ra.
:::

Bản tiêu chuẩn yêu cầu như vậy. Khi một dòng kết thúc bằng các bước, dòng sau bắt đầu bằng chính số đo cuối cùng ấy, viết dưới dạng giá trị chứ không phải bước. Chương trình đọc so hai số. Trong tệp hỏng của chúng ta, nó thấy 109 ở nơi phải là 128, và nó dừng lại với dòng cuối của kết quả in ra ở trên. Nó nói "line 15", dòng chắc chắn có lỗi. Nó không thể nói dấu nào.

Một con số như thế, không mang thêm điều gì mới và chỉ có mặt để so sánh, là một *giá trị kiểm tra*. Bạn sẽ gặp nó ở nhiều nơi. Chữ số cuối dưới các vạch đen ở bìa sau một cuốn sách là một giá trị như vậy, chữ số cuối của số CAS cũng vậy. Nó chỉ tốn vài kí tự, và nó biến một lỗi im lặng thành một lỗi lên tiếng.

::: misconception mis:fil-packed-is-worse (Dạng mà tôi đọc được thì an toàn hơn)
*Người ta nghĩ:* tôi đọc được bảng viết thường bằng chính mắt mình, nên nó an toàn hơn dòng nén.

*Thật ra:* bạn đọc được nó, và đó là điều tốt. Nhưng bạn sẽ không đọc 4000 con số. Một tệp được an toàn là nhờ một phép kiểm tra mà chương trình lần nào cũng làm được: số điểm, giá trị cuối, một tổng (@sec:fil-one-lost). Bảng viết thường cũng có thể mang những thứ ấy, nhưng phần lớn thì không. Nếu bạn tự ghi tệp, hãy ghi số hàng vào phần đầu. Chỉ một dòng thôi, và nó tìm ra lỗi hay gặp nhất: đoạn cuối bị thiếu.
:::

::: figure fig:fil-check-unpack {fig=f5-03-check-unpack width=1}
Dùng cho phần tự kiểm tra: một dòng nén với các ô trống cho số đo.
:::

::: check chk:a-spectrum-in-53-characters
1. Hãy cắt dòng ở @fig:fil-check-unpack thành từng mẩu, rồi viết các số đo vào ô.
2. Một tệp có `FIRSTX= 400`, `LASTX= 700` và `NPOINTS= 301`. Bước của x là bao nhiêu? Số đo thứ ba ở x bằng bao nhiêu?
3. Khi đọc một phổ, người ta quên hệ số `YFACTOR`. Trong hình có gì sai, và có gì vẫn đúng?
4. Một dấu ở giữa dòng nén bị mất, mà giá trị cuối vẫn khớp. Sao lại như thế được? Hãy nghĩ đến dấu `%`.
:::
