---
title: Gần như bằng nhau
source: content/F5-programming-and-data-for-chemists/02-tests/02-nearly-the-same.md
source_hash: 0689b551
translator: agent:vi-2026-12
reviewed_by: ""
---

Nguyên tử thì ta đếm, và một số đếm chỉ có đúng hoặc sai. Phần lớn các con số trong hoá học không phải là số đếm. Chúng do đo hoặc tính mà có, và chúng có phần thập phân. Với chúng, câu hỏi "có bằng nhau không?" hoá ra là câu hỏi sai.

## Một phần mười cộng hai phần mười có bằng ba phần mười không? {#sec:tst-equal}

Ở đầu chương bạn đã ghi lại một dự đoán. Đây là chương trình.

::: example ex:tst-tenths (Ba phần mười)

```go file=examples/F5/cmd/02-tenths/main.go region=tenths
a, b, c := 0.1, 0.2, 0.3
fmt.Println(a+b == c)
fmt.Println(a + b - c)
```

Ta chạy nó, và nó in ra hai dòng:

```text
false
5.551115123125783e-17
```

Dòng đầu nói rằng tổng không phải là 0,3. Dòng thứ hai nói lệch bao nhiêu. Chữ `e-17` ở cuối nghĩa là "nhân với $10^{-17}$", vậy tổng thừa ra $5{,}6 \times 10^{-17}$. Như thế có nhiều không? Nếu 0,3 là quãng đường từ đây lên Mặt Trăng, thì tổng ấy trượt khỏi Mặt Trăng 70 nanomet. Đó là một phần nghìn bề dày của sợi tóc.
:::

Chương trình không cộng sai. Chỗ sai có từ trước đó, khi bạn gõ 0.1. Con người viết số bằng phần mười, phần trăm, phần nghìn. Máy chỉ có một phần hai, một phần tư, một phần tám và cứ thế, và mỗi mảnh thì nó hoặc lấy, hoặc bỏ. Hãy thử ghép một phần mười từ những mảnh ấy (@fig:tst-binary). Một phần mười sáu là 0,0625. Thêm 1/32, bạn có 0,09375. Mảnh tiếp theo vừa chỗ là 1/256. Bạn đến gần hơn, gần hơn nữa, và không bao giờ tới. Trong cách viết của chúng ta, một phần ba cũng gây ra đúng phiền toái ấy: 0,333 và cứ thế, không bao giờ hết.

::: figure fig:tst-binary {fig=f5-02-tenth-in-binary width=1}
Một phần mười ghép từ những lần chia đôi. Ô có số 1 là mảnh được lấy, ô có số 0 là mảnh bị bỏ.
:::

Máy phải dừng ở đâu đó. Một `float64` giữ 53 vị trí như vậy, đếm từ mảnh đầu tiên được lấy. Trong cách viết của chúng ta, đó là chừng 16 chữ số. Vậy cả 0,1, 0,2 lẫn 0,3 đều lệch một chút, mỗi số một kiểu, và ba chỗ lệch nhỏ ấy không bù cho nhau.

::: definition def:tst-rounding-error (Sai số làm tròn) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sai số làm tròn** là hiệu giữa một con số và con số gần nó nhất mà máy giữ được.
:::

Đó không phải là lỗi của bạn, và không chương trình nào tốt hơn mà xoá được nó. Nó là tính chất của cái hộp.

Ví dụ của chúng ta có một cái bẫy, và người muốn khoe nó với bạn bè thường mắc phải. Hãy gõ các con số mà không dùng hộp:

```go file=examples/F5/cmd/02-tenths/main.go region=constants
fmt.Println(0.1+0.2 == 0.3)
```

Dòng này in ra `true`. Trong Go, những con số bạn gõ thẳng ra như thế là *hằng*. Trình biên dịch tính với chúng một cách chính xác, như người ta tính với phân số, trước khi chương trình chạy [@gospec2026]. Chỉ khi một con số được cất vào hộp thì nó mới bị cắt còn 53 vị trí. Vậy một bài kiểm thử với các con số trần có thể có đèn xanh, trong khi đúng tổng ấy ở một chương trình thật thì không.

## Các khoảng trống rộng dần {#sec:tst-gaps}

Trong máy, hai số đứng cạnh nhau cách nhau bao xa? Điều đó tuỳ chỗ bạn nhìn. Với 53 vị trí, bước sang số tiếp theo luôn là một *tỉ lệ* gần như không đổi của con số, nên số càng lớn thì bước càng rộng. @fig:tst-gaps vẽ một cái máy nhỏ chỉ có bốn vị trí, và ở đó bạn thấy được chuyện này.

::: figure fig:tst-gaps {fig=f5-02-gaps-between-numbers width=1}
Mọi số từ 1 đến 16 mà một cái máy có bốn vị trí nhị phân giữ được. Bên dưới là các bước của cái máy trên bàn bạn.
:::

Sau 1, số tiếp theo cách $2{,}2 \times 10^{-16}$. Sau 1000, bước là $1{,}1 \times 10^{-13}$. Sau $10^{16}$, bước là 2, và các số lẻ đã biến mất. Nếu bạn có mười triệu tỉ và cộng thêm 1 thì không có gì xảy ra. Làm mười lần, vẫn chưa có gì xảy ra.

Với nhà hoá học, một sai số như thế chẳng là gì. Nhưng các sai số cũng cộng dồn. Hãy cho một phần mười vào hộp mười lần:

```go file=examples/F5/cmd/02-tenths/main.go region=loop
sum := 0.0
for i := 0; i < 10; i = i + 1 {
    sum = sum + 0.1
}
fmt.Println(sum, sum == 1)
```

```text
0.9999999999999999 false
```

Nếu một chương trình đợi trong vòng lặp như thế cho đến khi `sum` bằng 1 thì nó đợi mãi mãi. Nó thấy 0.9999999999999999, rồi 1.0999999999999999, và cứ thế đi tiếp. Đừng viết đồng hồ theo kiểu này. Hãy đếm số bước bằng một `int`, rồi tính thời gian từ số thứ tự của bước.

::: figure fig:tst-add-tenth {fig=f5-02-add-a-tenth width=1}
Tổng lệch khỏi giá trị thật bao nhiêu khi cộng 0,1 đến 1000 lần. Đồ thị gãy khúc ở chỗ tổng vượt qua 16 và 64. Ở đó khoảng trống giữa các số của máy rộng ra, và mỗi phép cộng được làm tròn theo một kiểu mới.
:::

Sau một nghìn bước, tổng nhỏ hơn giá trị thật $1{,}4 \times 10^{-12}$. Sai số lớn lên chậm, và cũng không đều. Muốn biết trước nó thì chỉ có cách làm chính phép cộng ấy. Cái chúng ta biết là độ lớn của nó.

## Đủ gần {#sec:tst-near}

Vậy chúng ta thôi hỏi hai số có bằng nhau không. Chúng ta hỏi chúng có gần nhau không.

::: definition def:tst-near (Gần) {lean="none: một định nghĩa, không có gì để chứng minh"}
Số nhận được *got* gần số mong muốn *want*, nếu $|\text{got} - \text{want}| \le s \times |\text{want}|$. Số $s$ là một tỉ lệ, và nó tên là **dung sai** tương đối: phần chênh lệch mà bạn chấp nhận. Bạn định nó trước khi nhìn câu trả lời.
:::

Trong Go, đó là một dòng. Hàm `math.Abs` cho một số bỏ dấu, tức là giá trị tuyệt đối:

```go file=examples/F5/near/near.go region=near
// Near says if got is as close to want as the share of want allows.
func Near(got, want, share float64) bool {
    return math.Abs(got-want) <= share*math.Abs(want)
}
```

Với tỉ lệ $10^{-12}$, cả hai tổng của chúng ta đều gần:

```go file=examples/F5/cmd/02-tenths/main.go region=near
fmt.Println(near.Near(a+b, c, 1e-12), near.Near(sum, 1, 1e-12))
```

Nó in ra `true true`.

Vì sao dùng tỉ lệ mà không dùng một hiệu cố định? Nhiều chương trình nói "cách nhau dưới $10^{-9}$ là bằng nhau". @fig:tst-share cho thấy quy tắc ấy gây ra gì trong hoá học, nơi các con số trải từ tích số tan của silver chloride (bạc clorua) đến số gam trong một bồn chứa. Với số nhỏ, quy tắc cố định chấp nhận cả một giá trị gấp đôi. Với số lớn, nó kêu ca vì một hạt bụi.

::: figure fig:tst-share {fig=f5-02-share-or-size width=1}
Hai cặp số, hai quy tắc. Tổng lớn là kết quả của một triệu lần cộng 0,1.
:::

Tỉ lệ có một chỗ yếu. Nếu số mong muốn là 0 thì tỉ lệ của nó cũng là 0, và chỉ số 0 chính xác mới là gần. Khi mong muốn số không, bạn phải nói một độ lớn, có đơn vị: "điện tích bằng không trong phạm vi $10^{-9}$ mol".

## Dung sai nào? {#sec:tst-which}

"Lấy $10^{-6}$ đi", người ta thường làm vậy. Có lí do thì tốt hơn, và bạn tìm lí do từ hai phía.

*Từ dưới lên:* dung sai phải rộng hơn những gì lúc nào cũng có. Đó là sai số làm tròn của máy, chừng $10^{-16}$ cho một bước và có lẽ $10^{-13}$ sau một phép tính dài. Nếu số mong muốn gõ lại từ một bảng thì chữ số cuối của nó cũng phải kể đến. Giá trị 249,677 đã được làm tròn đến ba chữ số thập phân. Nó có thể lệch 0,0005, tức là một tỉ lệ $2 \times 10^{-6}$.

*Từ trên xuống:* dung sai phải hẹp hơn lỗi nhỏ nhất mà bạn muốn thấy. Trong khối lượng mol, đó là một nguyên tử hydrogen bị mất. Với phèn xanh, đó là 1,008 trên 249,677, một tỉ lệ $4 \times 10^{-3}$. Hai chữ số đổi chỗ cho nhau, 249,767 thay vì 249,677, cho tỉ lệ $3{,}6 \times 10^{-4}$.

Giữa $2 \times 10^{-6}$ và $3{,}6 \times 10^{-4}$ còn nhiều chỗ. Lấy số nào ở giữa cũng được, và bạn nói được vì sao.

::: figure fig:tst-tolerance {fig=f5-02-set-the-tolerance width=1 interactive=set-the-tolerance}
Năm câu trả lời cho khối lượng mol của phèn xanh. Trên trang web, bạn dịch chuyển dung sai, và thấy câu trả lời tốt bị loại ở một phía, câu trả lời xấu lọt qua ở phía kia.
:::

::: pitfall pit:tst-widen (Đèn đỏ, vậy tôi nới dung sai)
Tối muộn, đèn đỏ, và hai con số trông gần như nhau. Bạn nới dung sai rộng gấp mười, và đèn xanh. Bạn học được gì? Không gì cả, và bạn đã trả giá bằng chính bài kiểm thử của mình.

Trước hết hãy tìm xem chênh lệch từ đâu ra. Nếu đó là do làm tròn, bạn nói được điều ấy, và chọn một dung sai mới với một lí do mới. Nếu đó là một nguyên tử hydrogen, thì suýt nữa bạn đã giấu nó đi.
:::

Kiểm thử một chương trình không phải là kiểm tra một phép đo. Dung sai của một khối lượng mol tính ra không liên quan gì đến cái cân của bạn. Khi có một khối lượng cân được tham gia, bạn cần độ không đảm bảo của nó, và đó là việc của tập sách về đo lường (@sec:rep-spare-digits nói nên mang theo bao nhiêu chữ số).

## Khi cái hộp quá nhỏ {#sec:tst-too-large}

Một `int` không có sai số làm tròn. Nó chính xác cho đến tận mép của nó, rồi sau đó xảy ra một chuyện tệ hơn.

::: example ex:tst-too-large (Cái tích lộn ngược)
Xếp 21 cái chai trên một giá thì có bao nhiêu thứ tự? Đáp án là $1 \times 2 \times 3 \times \dots \times 21$. Ta để chương trình nhân, và in ra từ 19 trở đi:

```go file=examples/F5/cmd/02-factorial/main.go region=factorial
product := 1
for n := 1; n <= 22; n = n + 1 {
    product = product * n
    if n >= 19 {
        fmt.Println(n, product)
    }
}
```

```text
19 121645100408832000
20 2432902008176640000
21 -4249290049419214848
22 -1250660718674968576
```

Với 20 cái chai có $2{,}4 \times 10^{18}$ thứ tự. Với 21 cái chai thì số thứ tự còn ít hơn không. Giá trị thật là $5{,}1 \times 10^{19}$. Số nguyên lớn nhất chứa được trong 64 bit là khoảng $9{,}2 \times 10^{18}$, và phần thừa đã bị cắt đi mà không có một lời nào.
:::

Các quy tắc của Go nói rằng đó không phải là lỗi [@gospec2026]. Con số quay vòng lại, như đồng hồ đếm cây số trong một chiếc xe cũ nhảy từ 99999 về 00000. Ở đây dấu trừ tố cáo nó. Đó là may mắn. Với 23 cái chai, chương trình sẽ nói 8128291617894825984, không có dấu trừ, và trông nó như mọi con số lớn khác. Số thật lớn gấp 3180 lần (@fig:tst-turns).

::: figure fig:tst-turns {fig=f5-02-whole-number-turns-over width=1}
Tích các số đến $n$ trong một số nguyên 64 bit. Hai điểm cuối sai, và chương trình không nói gì.
:::

Cái gì giúp được? Một bài kiểm thử ở biên (@alg:tst-choose), và một chương trình biết từ chối thứ không vừa. Bộ phân tích cú pháp của Chương 1 làm như vậy: nó không nhận con số nào có hơn sáu chữ số.

::: figure fig:tst-check-near {fig=f5-02-check-near width=1}
Hình cho phần tự kiểm tra: bốn câu trả lời, mỗi câu kèm số mong muốn, và một quy tắc cho tất cả.
:::

::: check chk:nearly-the-same
1. Trong bốn cặp ở @fig:tst-check-near, cặp nào gần, với tỉ lệ một phần nghìn?
2. Vì sao `a+b == c` là sai với 0,1; 0,2 và 0,3, nhưng lại đúng với 0,25; 0,5 và 0,75?
3. Bạn kiểm thử khối lượng mol của một protein, khoảng 14 000 g/mol. Chương trình không được làm mất một nguyên tử hydrogen nào. Dung sai phải nằm giữa hai tỉ lệ nào, nếu số mong muốn có một chữ số thập phân?
4. Một chương trình đếm số phân tử trong một giọt bằng một `int`. Một giọt nước có $1{,}7 \times 10^{21}$ phân tử. Bạn đoán chuyện gì sẽ xảy ra?
:::
