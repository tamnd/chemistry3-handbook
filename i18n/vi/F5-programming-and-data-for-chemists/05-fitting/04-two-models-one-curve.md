---
title: Hai mô hình, một đường cong
source: content/F5-programming-and-data-for-chemists/05-fitting/04-two-models-one-curve.md
source_hash: 712807ea
translator: agent:vi-2026-12
reviewed_by: ""
---

Sau một chớp sáng, mẫu chất phát sáng, rồi ánh sáng ấy tắt dần. Một sinh viên khớp một phân rã và được $r^2 = 0{,}9987$. Cậu hài lòng. Một sinh viên khác nói: "Trong này có hai loại phân tử. Loại này sáng lâu gấp đôi loại kia." Cô khớp hai phân rã, và đường cong của cô đi qua các điểm còn đẹp hơn. Ai đúng? Và các điểm nói được đến đâu về chuyện này?

## Hai phân rã trông như một {#sec:cur-two-that-look-like-one}

Chúng ta thử được, vì chúng ta tự tạo ra được ánh sáng ấy. Lấy một nửa ánh sáng từ các phân tử có $k = 1$ và một nửa từ các phân tử có $k = 2$, đều tính theo mỗi nano giây. Tín hiệu là $\tfrac12\mathrm{e}^{-t} + \tfrac12\mathrm{e}^{-2t}$, với 41 số đo từ 0 đến 4 nano giây và không có sai số. Không thể có trường hợp nào tốt hơn. Chẳng thiết bị thật nào tốt đến vậy.

::: example ex:cur-two-decays (Một phân rã thay cho hai)
Chúng ta khớp một phân rã duy nhất với độ cao tự do. Chương trình `05-models` in ra độ cao (`height`), $k$, $r^2$ và độ lệch lớn nhất (`largest miss`):

```text
$ go run ./F5/cmd/05-models
one decay: height 0.977  k 1.340  r2 0.9987  largest miss 0.0226
```

Vậy mô hình sai có $r^2 = 0{,}9987$. Hằng số của nó là 1,34, và *trong mẫu không có phân tử nào mang hằng số này*. Đó là một kiểu trung bình. Độ lệch lớn nhất nằm ở lúc đầu, 2,3 phần trăm của tín hiệu.
:::

::: figure fig:cur-two-decays-one-line {fig=f5-05-two-decays-one-line width=1}
Ở trên: tổng của hai phân rã vẽ thành điểm, và phân rã duy nhất tốt nhất. Ở dưới: phần còn lại, vẽ lớn gấp hai mươi lần. Đó là một hình sóng, và ngẫu nhiên không làm ra sóng.
:::

Nhìn thấy nửa dưới của @fig:cur-two-decays-one-line, bạn biết rằng một phân rã là chưa đủ. Với những số đo đúng đến 0,2 phần trăm, ai cũng thấy. Với những số đo đúng đến 1 phần trăm và một con mắt đã quen, bạn vẫn thấy được, vì hình vòng cung kéo dài qua nhiều điểm. Với 5 phần trăm thì không ai thấy nổi. Mô hình không hề tốt lên trong lúc ấy. Chỉ là bạn thấy ít đi.

Vậy cô sinh viên thứ hai đúng. Có hai phân rã, và cô cầm bằng chứng trong tay. Nhưng bây giờ cô muốn biết đó là *hai phân rã nào*.

## Hai phân rã nào? {#sec:cur-which-two}

Hãy đưa cho chương trình những cặp hằng số sai, và để nó chỉ chọn hai độ cao.

```go file=examples/F5/cmd/05-models/main.go region=pairs
slow, fast := []float64{0.9, 1, 1.1, 1.2}, []float64{1.8, 2, 2.3, 2.8}
for n := range slow {
    two := func(p []float64, t float64) float64 {
        return p[0]*math.Exp(-slow[n]*t) + p[1]*math.Exp(-fast[n]*t)
    }
    best, err := fit.Fit(two, t, y, []float64{0.5, 0.5})
    if err != nil {
        fmt.Println(err)
        return
    }
    typical := math.Sqrt(best.Sum / float64(len(t)))
    fmt.Printf("k %.1f and %.1f: heights %.2f and %.2f  typical miss %.4f\n",
        slow[n], fast[n], best.P[0], best.P[1], typical)
}
```

*Độ lệch điển hình* là căn bậc hai của trung bình các bình phương độ lệch. Nó có đơn vị của tín hiệu, nên bạn so sánh được với sai số của thiết bị. Kết quả in ra như sau; chữ `typical miss` ở cuối dòng là độ lệch điển hình:

```text
k 0.9 and 1.8: heights 0.36 and 0.64  typical miss 0.0008
k 1.0 and 2.0: heights 0.50 and 0.50  typical miss 0.0000
k 1.1 and 2.3: heights 0.65 and 0.35  typical miss 0.0011
k 1.2 and 2.8: heights 0.80 and 0.20  typical miss 0.0030
```

Hàng thứ hai là sự thật. Nhưng hãy nhìn hàng thứ ba. Các hằng số của nó sai 10 và 15 phần trăm, các độ cao là 65 và 35 thay vì 50 và 50, vậy mà nó chỉ lệch khỏi các điểm một phần nghìn. Ngay cả cặp cuối cùng, trong đó một nửa số phân tử đã co lại còn một phần năm, cũng chỉ lệch 0,3 phần trăm. Nếu các số đo của bạn đúng đến 1 phần trăm, thì với bạn cả bốn cặp là như nhau.

::: figure fig:cur-pairs {fig=f5-05-pairs-that-agree width=1}
Bốn cặp hằng số với hai độ cao tốt nhất của từng cặp. Trên trang giấy, chúng là một đường duy nhất. Ở dưới, chênh lệch so với đường cong thật được vẽ lớn gấp một trăm lần, và dải xám là sai số 1 phần trăm.
:::

::: figure fig:cur-mix {fig=f5-05-mix-two-decays width=1 interactive=mix-two-decays}
Bạn dịch hai hằng số đi được bao xa trước khi đường cong ra khỏi dải sai số? Trên trang web, bạn tự tay dịch chúng, và các độ cao đi theo.
:::

Các số của hai phân rã bù cho nhau. Loại chậm nhiều lên một chút, nhanh lên một chút, và tổng vẫn ở nguyên chỗ cũ. Đó là @law:cur-tied với bốn số thay vì hai. Thung lũng dài đến mức bạn có thể đi bộ qua nửa đất nước mà vẫn ở cùng một độ cao so với mặt hồ.

Vậy cô sinh viên thứ hai viết ra được gì? Với sai số 1 phần trăm, máy tính đã làm cho cô một lần đo mô phỏng. Ở đó, một phân rã để lại độ lệch điển hình 0,016. Hai phân rã để lại 0,012, gần bằng sai số của thiết bị. Vậy dữ liệu nói: *nhiều hơn một phân rã*. Hai phân rã ra $1{,}11 \pm 0{,}09$ và $2{,}9 \pm 0{,}8$, với các độ cao 0,71 ± 0,13 và 0,30 ± 0,13. Con số lớn sau dấu ± nói: *hai phân rã nào thì tôi không nói cho bạn được.* Cả hai câu đều phải có trong bản báo cáo. Nếu cô biết một trong hai hằng số từ một mẫu tinh khiết, cô có thể giữ cố định nó, và ba số còn lại sẽ tốt lên nhiều.

## Cái thang của r² {#sec:cur-ladder}

Đường cong của cô đi qua các điểm đẹp hơn của cậu. Đó có phải là một lí lẽ không? Ít hơn người ta tưởng. *Mô hình có thêm một số tự do bao giờ cũng đến gần các điểm ít nhất là bằng mô hình cũ.* Nó làm được mọi thứ mà mô hình nhỏ làm được, và có thêm một cách để uốn cong. Vì thế $r^2$ chỉ có leo lên.

::: figure fig:cur-ladder {fig=f5-05-r-square-ladder width=1}
$r^2$ của các đa thức có từ hai đến tám số tự do, trên tám điểm của một phân rã có sai số. Cứ thêm một số là nó leo lên, và cuối cùng chạm 1. Các vòng tròn cho thấy mỗi mô hình lệch khỏi số đo tiếp theo bao xa. Trung bình của 100 000 lần đo mô phỏng.
:::

Hãy đi đến cùng. Tám điểm và một đa thức có tám số tự do: đường cong đi qua từng điểm, $S$ bằng không, và $r^2$ đúng bằng 1. Đây có phải là mô hình tốt nhất không? Hãy hỏi nó xem tiếp theo là gì.

::: example ex:cur-next-point (Số đo tiếp theo)
Tám số đo của $\mathrm{e}^{-t}$, từ $t = 0$ đến 1,75, cách nhau 0,25, mỗi số có sai số ngẫu nhiên 0,02. Chúng ta khớp một đa thức rồi hỏi nó giá trị ở $t = 2{,}5$. Giá trị đúng là 0,082. Bảng cho độ lệch điển hình của dự báo này và $r^2$ trung bình trên tám điểm.

| mô hình | số tự do | $r^2$ trung bình | độ lệch ở $t = 2{,}5$ |
| ---------------- | --: | --: | --: |
| đa thức bậc 1 | 2 | 0,939 | 0,34 |
| bậc 2 | 3 | 0,995 | 0,19 |
| bậc 3 | 4 | 0,997 | 0,20 |
| bậc 5 | 6 | 0,999 | 2,3 |
| bậc 7 | 8 | 1 | 67 |
| $\mathrm{e}^{-kt}$ | 1 | 0,995 | 0,005 |

Dự báo của mô hình "hoàn hảo" sai đến 67, cho một tín hiệu chưa bao giờ ra khỏi khoảng từ 0 đến 1. Định luật phân rã chỉ có một số tự do, và nó lệch 0,005.
:::

::: figure fig:cur-next-point {fig=f5-05-next-point width=1 interactive=next-point}
Năm đa thức trên cùng tám điểm. Ở nơi có điểm, đa thức nào cũng tốt. Sau điểm cuối cùng, chúng chia tay nhau. Các số đo là mô phỏng.
:::

Tám số của đa thức cuối cùng đã học được gì? Các sai số. Mỗi điểm tình cờ cao hơn hay thấp hơn một chút, và đường cong uốn mình đi theo từng chuyện tình cờ ấy. Lần sau, những chuyện tình cờ sẽ khác.

::: definition def:cur-overfitting (Quá khớp) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Quá khớp** là cho mô hình nhiều số tự do đến mức nó đi theo cả sai số của các điểm. Nó đến gần hơn những điểm nó đã thấy, và ra xa hơn những điểm nó chưa thấy.
:::

::: misconception mis:cur-higher-r2 (r² cao hơn cho biết mô hình tốt hơn)
*Người ta nghĩ:* $r^2$ cho biết mô hình tốt đến đâu, nên mô hình có $r^2$ cao hơn là mô hình đúng. Đã 0,999 thì không còn gì phải nghi ngờ.

*Thật ra:* $r^2$ cho biết mô hình lấy đi bao nhiêu phần độ phân tán của các điểm. Mô hình có nhiều số tự do hơn bao giờ cũng lấy đi ít nhất là bằng ấy. Và với những dữ liệu tăng hay giảm mạnh, ngay cả một hình dạng sai cũng đến gần 1. Andrej-Nikolai Spiess và Natalie Neumeyer đã tính hàng nghìn đường cong mà họ biết mô hình thật, rồi khớp chúng với mô hình đúng và với những mô hình sai. $r^2$ thường chỉ đổi ở chữ số thứ ba đến thứ năm, trong khi những thước đo khác cho thấy khác biệt lớn hơn nhiều [@spiess2010]. Hãy nhìn hình dạng của phần còn lại, so sánh độ lệch điển hình với sai số của các số đo, và đếm số tự do (@sec:cur-ladder).
:::

::: figure fig:cur-error-high-r {fig=f5-05-error-high-r width=1}
Ý nghĩ sai và điều nằm sau nó. Cả hai phép khớp có $r^2$ trên 0,998. Phần còn lại cho thấy chúng khác nhau.
:::

## Giữ lại vài điểm {#sec:cur-keep-back}

Có một phép thử công bằng, và nó xưa như trường học. Ai học thuộc lòng đáp án thì làm tốt các câu hỏi cũ. Vậy hãy hỏi một câu mới.

Hãy cất riêng vài điểm trước khi khớp. Khớp các mô hình với những điểm còn lại. Rồi xem mỗi mô hình lệch bao xa khỏi những điểm mà nó chưa từng thấy. Mô hình nào đã đi theo những chuyện tình cờ sẽ hỏng ở đó. Cách này dùng được với mọi mô hình, và bạn không cần lí thuyết nào cho nó.

::: figure fig:cur-keep-back {fig=f5-05-keep-some-back width=1}
Những điểm để khớp và những điểm để thử. Mô hình không thấy các điểm bên phải cho đến khi đã đưa ra câu trả lời.
:::

Việc này có cái giá của nó. Bạn khớp với ít điểm hơn, và phải chọn các điểm thử trước khi biết kết quả. Ai nhìn trước rồi mới chọn là tự lừa mình. Khi có nhiều lần đo, tốt nhất là giữ lại trọn một lần đo, vì các điểm của cùng một lần đo có chung những cái sai. Chúng ta sẽ cần ý này ở mục sau.

Còn nếu bạn chỉ có mười điểm? Khi đó hãy so sánh độ lệch điển hình với những gì bạn biết về sai số, và hãy khiêm tốn. Nếu hai mô hình tốt ngang nhau, hãy nói như thế và đưa ra cả hai. Nếu một mô hình có lí do trong hoá học, còn mô hình kia chỉ là một đường cong dễ uốn, hãy chọn cái có lí do.

## Nên đo trong bao lâu? {#sec:cur-how-long}

Nhiều khi mô hình thì đúng, còn dữ liệu mới là chỗ rắc rối. Người ta đã đo vào những lúc mà các số đo chẳng nói được bao nhiêu. Điều này tính được trước khi ai đó bật thiết bị lên.

::: example ex:cur-how-long (Dừng lần đo ở đâu)
Chúng ta dự định lấy 21 số đo cách đều nhau, mỗi số có sai số bằng 1 phần trăm của mức đầu. Độ cao thì chưa biết. Bảng cho độ không đảm bảo của $k$ tính bằng phần trăm, với những lần đo kéo dài đến $kt = 0{,}5$; 1; 2 và 4. Ở hàng thứ nhất, chúng ta biết tín hiệu kết thúc ở đâu, chẳng hạn ở số không. Ở hàng thứ hai, mức cuối cũng là một số tự do.

| mức cuối | $kt = 0{,}5$ | 1 | 2 | 4 |
| -- | --: | --: | --: | --: |
| đã biết | 1,9 | 1,2 | 1,0 | 1,2 |
| tự do | 27 | 8,7 | 3,5 | 2,0 |

Khi đã biết mức cuối, chỉ cần đo trong một hay hai lần $1/k$ là đủ. Khi mức cuối tự do, một lần đo dừng ở $kt = 0{,}5$ gần như vô giá trị: 27 phần trăm. Trong nửa đầu của đoạn đi xuống, các điểm không thể biết đường cong chậm và còn xuống rất sâu, hay nhanh và sắp hết.
:::

Hãy nhìn dọc cột thứ nhất. Các số đo vẫn thế, thiết bị vẫn thế. Chỉ một con số bạn không biết đã làm kết quả tệ đi mười bốn lần. Vậy hãy đo mức cuối nếu đo được, hoặc chờ đến khi nó hiện ra. Đó là con đường rẻ nhất đến một hằng số tốt hơn, và sau này không chương trình nào làm thay bạn được.

::: figure fig:cur-check-models {fig=f5-05-check-models width=1}
Dùng cho phần tự kiểm tra: cùng các số đo với hai mô hình. Bịa ra, với sai số 0,02 cho mỗi số đo.
:::

::: check chk:two-models-one-curve
1. Trong @fig:cur-check-models, mô hình thứ nhất có hai số tự do và độ lệch điển hình 0,021. Mô hình thứ hai có năm số và độ lệch điển hình 0,018. Sai số của một số đo là 0,02. Dữ liệu cho phép mô hình nào, và bạn sẽ dùng mô hình nào?
2. Hai phân rã có $k = 1{,}00$ và $k = 1{,}05$ trộn lẫn vào nhau. Chương trình sẽ tìm thấy gì, và bạn nói được gì?
3. Một mô hình có thêm một số tự do mà $r^2$ lại *nhỏ hơn* trên cùng các điểm. Chuyện gì đã xảy ra?
4. Bạn muốn biết $k$ đúng đến 2 phần trăm. Bạn có một lần đo đến $kt = 0{,}5$, và chưa biết mức cuối. Thêm một số đo nào thì giúp được nhiều nhất?
:::

Từ đầu đến giờ, mọi con số sau dấu ± đều giống nhau ở một điểm. Chương trình tạo ra chúng, từ các điểm của một dãy duy nhất. Như thế đã đủ chưa?
