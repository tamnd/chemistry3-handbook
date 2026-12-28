---
title: Ba con số cho một sai số
source: content/Q2-computational-chemistry/12-how-wrong-is-it/02-three-numbers-for-an-error.md
source_hash: "27bdc80d"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử cho một sai số. Mười phân tử cho mười sai số, và không ai muốn đọc mười con số. Trong mục này bạn gom chúng thành vài con số mà một người bạn dùng được, và bạn thấy những gì bị mất đi giữa chừng.

## Mười sai số tính bằng tay {#sec:err-four-numbers}

Đây là mười trong 74 phân tử của chúng ta. Mọi giá trị đều là năng lượng Gibbs cho bước đi từ pha khí vào nước, tính bằng kJ/mol.

| Phân tử | Đo được | Tính được | $d$ |
| --- | ---: | ---: | ---: |
| ethane | 7,7 | 10,3 | +2,6 |
| hexane | 10,4 | 11,9 | +1,5 |
| ethylene | 5,4 | 9,7 | +4,4 |
| benzene | −3,8 | −3,4 | +0,4 |
| toluene | −3,8 | −3,3 | +0,5 |
| methanol | −21,3 | −14,6 | +6,7 |
| ethanol | −20,9 | −14,2 | +6,7 |
| acetone | −15,9 | −14,7 | +1,2 |
| methyl acetate | −13,1 | −16,0 | −2,9 |
| ethyl acetate | −12,3 | −15,7 | −3,4 |

Đây là một danh sách con số về mười chất lỏng và chất khí, không ai cần có chúng trên bàn. Ở hai dòng, chữ số cuối của $d$ không bằng hiệu của hai số đã làm tròn đứng bên cạnh, vì chúng tôi chỉ làm tròn ở bước cuối.

::: definition def:err-me (Bốn con số cho một danh sách sai số) {lean="none: một định nghĩa, không có gì để chứng minh"}
Với các sai số $d_1, \dots, d_n$ của một phương pháp trên $n$ phân tử, sai số trung bình, sai số tuyệt đối trung bình và căn của trung bình bình phương sai số là
$$ \mathrm{ME} = \frac1n \sum d_i, \qquad \mathrm{MAE} = \frac1n \sum |d_i|, \qquad \mathrm{RMSE} = \sqrt{\frac1n \sum d_i^2} . $$ {#eq:err-four}
Con số thứ tư là *trường hợp tệ nhất*, tức là $|d_i|$ lớn nhất.
:::

::: example ex:err-by-hand (Bốn con số cho mười phân tử)
*Hãy tính bốn con số cho mười sai số của bảng.*

*Sai số trung bình.* Cộng mười sai số cùng với dấu của chúng. Tổng là 17,7, nên ME $= 1{,}8$ kJ/mol. Tính trung bình thì chương trình hơi cao một chút.

*Sai số tuyệt đối trung bình.* Bỏ dấu đi. Bây giờ tổng là 30,3, và MAE $= 3{,}0$ kJ/mol.

*Căn của trung bình bình phương.* Các bình phương là 6,8; 2,3; 19,4; 0,2; 0,3; 44,9; 44,9; 1,4; 8,4 và 11,6. Tổng của chúng là 140, trung bình là 14,0, và căn của nó là RMSE $= 3{,}7$ kJ/mol.

*Trường hợp tệ nhất* là 6,7 kJ/mol, ở methanol và ethanol.

*So sánh.* Một phương pháp, một danh sách, mà các câu trả lời là 1,8; 3,0; 3,7 và 6,7. Nếu một bài báo nói "sai số vào khoảng 2 kJ/mol", hãy hỏi đó là con số nào.
:::

Bây giờ bạn trả lời được câu hỏi ở đầu chương. Với cả 74 phân tử, sai số trung bình là 1,3 kJ/mol và trường hợp tệ nhất là 6,7. Câu trả lời là C.

## Vì sao chúng đứng theo thứ tự này {#sec:err-order}

Bốn con số của ví dụ lớn dần từ trái sang phải. Đó không phải là tình cờ.

::: law law:err-order (Thứ tự của bốn con số) {lean="none: hai bước đại số phổ thông, được yêu cầu làm trong exr:err-order"}
Với mọi danh sách sai số,
$$ |\mathrm{ME}| \le \mathrm{MAE} \le \mathrm{RMSE} \le \max |d_i| . $$ {#eq:err-order}
Hai số đầu bằng nhau nếu mọi sai số cùng dấu. Ba số cuối bằng nhau nếu mọi sai số có cùng độ lớn.
:::

Hãy đọc các bậc giữa chúng như những lời nhắn.

- *ME và MAE cách xa nhau.* Các sai số trái dấu triệt tiêu nhau trong trung bình. Khi ấy sai số trung bình gần không có nghĩa là phương pháp sai về cả hai phía, chứ không phải là nó đúng.
- *MAE và RMSE cách xa nhau.* Có vài sai số lớn hơn hẳn phần còn lại, vì bình phương làm cho sai số lớn nặng cân hơn.
- *RMSE và trường hợp tệ nhất cách xa nhau.* Có một điểm lẻ loi, và ai đó nên xem lại nó.

::: misconception mis:err-mean-zero (Sai số trung bình bằng không nghĩa là không có sai số)
"Sai số trung bình của phương pháp là 0,1 kJ/mol, vậy nó tốt đến 0,1 kJ/mol." Nghe có vẻ đúng, vì với một cái cân thì sai số trung bình chính là thứ người ta sửa. Nhưng một chương trình sai +20 ở một nửa số phân tử và sai −20 ở nửa kia cũng có sai số trung bình bằng không. Trong @sec:err-four-numbers, sai số trung bình là 1,8 kJ/mol, và không phân tử nào trong mười phân tử sai 1,8. Chúng tôi đoán rằng người đọc những bảng chỉ có một cột sẽ mắc lỗi này. Chúng tôi không tìm thấy nghiên cứu nào về nó.
:::

@fig:err-mean-abs-worst cho thấy các con số thay đổi ra sao khi danh sách dài thêm. Trên màn hình, bạn thêm từng phân tử một.

::: figure fig:err-mean-abs-worst {fig=q2-12-mean-abs-worst width=1 interactive=mean-abs-worst}
Mười sai số của bảng là các điểm, ba trong bốn con số là các đường. Sai số trung bình có thể giảm khi thêm một phân tử, còn trường hợp tệ nhất thì không bao giờ.
:::

## Một đồ thị tốt cho thấy gì {#sec:err-points-and-line}

Nhiều bài báo vẽ đồ thị của giá trị tính được theo giá trị đo được. Một phương pháp hoàn hảo đặt mọi điểm lên đường thẳng của các giá trị bằng nhau.

::: figure fig:err-points-and-line {fig=q2-12-points-and-line width=1}
Cả 74 phân tử, giá trị tính được theo giá trị đo được, cùng đường thẳng của các giá trị bằng nhau. Sai số của một phân tử là khoảng cách theo chiều đứng từ điểm của nó đến đường thẳng. Mỗi loại có một kiểu dấu riêng.
:::

Hãy nhìn @fig:err-points-and-line một lúc rồi hẵng đọc tiếp. Các điểm đúng là đi theo đường thẳng. Nhưng các alcohol cùng nhau nằm phía trên nó, còn phần lớn các ester nằm phía dưới. Không con số riêng lẻ nào của @def:err-me nói cho bạn điều này. Chúng ta trở lại chuyện ấy ở @sec:err-lists-hide.

Dưới những đồ thị như vậy bạn thường gặp một độ tương quan, một con số bằng 1 khi các điểm nằm trên *một* đường thẳng đi lên nào đó. Với 74 phân tử của chúng ta, nó là 0,95. Nghe thì tuyệt vời. Rồi hãy nhìn @fig:err-not-correlation.

::: figure fig:err-not-correlation {fig=q2-12-difference-not-correlation width=1}
Hai phương pháp có cùng độ tương quan 0,95. Bên trái là các giá trị tính được của tệp. Bên phải là một phương pháp do chúng tôi nghĩ ra, lần nào cũng cho số gấp đôi. Sai số tuyệt đối trung bình của nó là 11,6 chứ không phải 3,0 kJ/mol.
:::

Phương pháp bên phải là do chúng tôi nghĩ ra. Nó lấy từng giá trị tính được của tệp rồi nhân đôi. Độ tương quan không đổi chút nào, vì các điểm vẫn nằm gần một đường thẳng. Có điều đó là một đường thẳng khác. Vậy độ tương quan cho bạn biết rằng một phương pháp xếp được các phân tử theo thứ tự, hay gần được như vậy. Nó không cho bạn biết rằng các con số là đúng.

::: misconception mis:err-correlation (Độ tương quan cao nghĩa là phương pháp tốt)
"Độ tương quan là 0,95, vậy phương pháp tốt đến năm phần trăm." Nghe có vẻ đúng, vì 1 trông như điểm tuyệt đối. Nhưng độ tương quan không nhận ra một điểm không sai chỗ hay một thang đo sai. Trong @sec:err-points-and-line, một phương pháp nhân đôi mọi thứ cũng có đúng 0,95. Hãy hỏi MAE và trường hợp tệ nhất, tính bằng kJ/mol. Chúng tôi không tìm thấy nghiên cứu nào về lỗi này ở những người đọc các con số tính được.
:::

::: figure fig:err-two-heaps {fig=q2-12-two-heaps-same-mean width=1}
Hai phương pháp do chúng tôi nghĩ ra, có cùng sai số tuyệt đối trung bình là 4 kJ/mol. Phương pháp thứ nhất lần nào cũng cao quá một lượng gần như nhau. Phương pháp thứ hai sai về cả hai phía, với độ lớn bất kì cho đến 10.
:::

Trong hai phương pháp của @fig:err-two-heaps, bạn chọn cái nào? Cái thứ nhất. Lần nào sai số của nó cũng gần như nhau, nên bạn có thể trừ nó đi, hoặc để nó mất đi trong một hiệu. Với cái thứ hai bạn chẳng làm được gì. MAE không phân biệt được hai cái, nhưng ME đứng bên cạnh thì được. Ở đống thứ nhất ME và MAE bằng nhau, ở đống thứ hai ME bằng không.

## Bạn nói con số nào với cô bạn của mình? {#sec:err-tell-a-friend}

Cô bạn của bạn có một phân tử mới, và cô muốn biết con số của mình có thể lệch bao xa. Sai số tuyệt đối trung bình không phải là câu trả lời. Khoảng một nửa số sai số lớn hơn nó, vì nó là một kiểu số ở giữa. Trong danh sách của chúng ta, 36 trong 74 sai số lớn hơn 3,0 kJ/mol.

Hai nhà hoá học đã xem xét kĩ điều này với các phiếm hàm. Họ lấy sai số tính cho mỗi nguyên tử của chín phiếm hàm, và với từng phiếm hàm, phần sai số nằm dưới MAE là từ 63 đến 76 phần trăm [@pernot2018]. Vậy ai coi MAE là sai số lớn nhất thì cứ ba hay bốn lần lại sai một lần. Hãy nói với cô độ lớn mà 95 trong 100 sai số không vượt qua. Với danh sách của chúng ta, đó là 6,4 kJ/mol, khoảng gấp đôi MAE.

Bài báo ấy còn một bài học thứ hai. Đây là năm trong chín phiếm hàm. Danh sách gồm năng lượng để tách hơn 200 phân tử thành các nguyên tử, và chúng tôi đã đổi đơn vị sang kJ/mol.

| Phiếm hàm | ME | MAE | Độ phân tán quanh trung bình | Từ sai số thấp nhất đến cao nhất |
| --- | ---: | ---: | ---: | ---: |
| B3LYP | +30 | 33 | 33 | 198 |
| CAM-B3LYP | +10 | **18** | 28 | 169 |
| LC-ωPBE | +12 | 21 | **27** | 173 |
| PBE0 | **−4** | 23 | 34 | 253 |
| B97-1 | +20 | 26 | 28 | **142** |

::: figure fig:err-four-winners {fig=q2-12-one-list-four-winners width=1}
Năm phiếm hàm trên một danh sách, xếp hạng theo bốn con số. Mỗi con số có một người thắng khác. Số liệu: Pernot và Savin 2018 [@pernot2018].
:::

Bốn cột, bốn người thắng. Không bài báo nào đứng sau một bảng như thế phải nói dối để gọi phiếm hàm của mình là tốt nhất. Chỉ cần chọn cột là đủ. Vì vậy một bài báo cẩn thận in ra nhiều hơn một con số, và nói trước khi thử rằng con số nào sẽ quyết định.

## Bao nhiêu trường hợp? {#sec:err-how-many}

Một MAE đến từ một danh sách, và một danh sách khác sẽ cho một MAE khác. Chúng cách nhau bao xa? Chúng ta thử được. Hãy bỏ 74 sai số vào một cái túi rồi bốc ra các danh sách gồm 5, 15 và 60 sai số, có bỏ lại, mỗi cỡ một nghìn danh sách.

::: figure fig:err-how-many {fig=q2-12-how-many-cases width=1}
Sai số tuyệt đối trung bình của 1000 danh sách cho mỗi cỡ, bốc từ 74 sai số. Thanh ngang chứa 95 trong 100 danh sách. Với năm phân tử thì gần như số nào từ 1 đến 5 kJ/mol cũng có thể hiện ra.
:::

Với 5 phân tử, MAE của 95 phần trăm số danh sách nằm từ 1,2 đến 4,8 kJ/mol. Với 15 thì từ 1,9 đến 4,0, và với 60 thì từ 2,4 đến 3,5. Độ phân tán giảm theo căn của số trường hợp, giống như với trung bình của nhiều số đọc (@law:sca-mean-of-many). Với những sai số đi theo hình chuông, có một quy tắc cho cây bút chì: MAE có độ không đảm bảo bằng $0{,}76/\sqrt{n}$ của chính nó. Với 15 trường hợp thì đó là khoảng một phần năm.

Nhiều bài báo so sánh các phương pháp trên 10 hay 20 phân tử rồi in MAE với hai chữ số thập phân. Nếu hai phương pháp có 3,0 và 3,4 kJ/mol trên 15 phân tử thì chưa ai thắng cả.

Bạn có thể làm tất cả việc này bằng một chương trình vài dòng. Mảnh thứ nhất tính bốn con số.

```go file=examples/Q2/doubt/doubt.go region=four
// Four gives the mean error, the mean absolute error, the RMSE and the worst case.
func Four(d []float64) (me, mae, rms, worst float64) {
    n := float64(len(d))
    for _, e := range d {
        me += e / n
        mae += math.Abs(e) / n
        rms += e * e / n
        worst = max(worst, math.Abs(e))
    }
    return me, mae, math.Sqrt(rms), worst
}
```

Mảnh thứ hai bốc lại. Nó dùng con xúc xắc của F5, để từ cùng một mầm thì ai cũng được cùng các danh sách (@sec:cur-a-die).

```go file=examples/Q2/doubt/doubt.go region=again
// Again draws many new lists from the errors d and takes the mean absolute error of each.
// It gives the two values between which 95 of 100 of them lie.
func Again(d []float64, seed, lists int) (low, high float64) {
    die := fit.Dice(seed)
    means := []float64{}
    for range lists {
        list := []float64{}
        for _, i := range fit.Draw(len(d), die) {
            list = append(list, d[i])
        }
        _, mae, _, _ := Four(list)
        means = append(means, mae)
    }
    sort.Float64s(means)
    return means[lists/40-1], means[lists-lists/40-1]
}
```

Với cả 74 phân tử và với từng loại, nó in ra:

```text
$ go run ./Q2/cmd/12-doubt ../data/Q2/hydration-kinds/extract/hydration.csv
kind                    n   ME  MAE RMSE worst  95 % of the MAE    next one   held
all                    74  1.3  3.0  3.7   6.7       2.5 to 3.5      1.3 ± 6.9  73 of 74
alkane                 10  1.5  1.5  1.6   2.6       1.0 to 1.9      1.5 ± 1.7  10 of 10
alkene                 10  4.2  4.2  4.2   4.6       4.0 to 4.4      4.2 ± 0.8   9 of 10
benzene with a chain    7  0.4  0.5  0.5   0.8       0.3 to 0.6      0.4 ± 0.9   6 of 7
alcohol                15  6.0  6.0  6.1   6.7       5.8 to 6.3      6.0 ± 1.1  14 of 15
ketone                 11  0.6  0.9  1.0   1.5       0.6 to 1.1      0.6 ± 1.9  10 of 11
ester                  21 -2.8  2.9  3.3   5.5       2.2 to 3.5     -2.8 ± 3.5  21 of 21
```

Các cột `next one` và `held` thuộc về @sec:err-next-one. Nếu bạn viết mười cái tên của @ex:err-by-hand sau tên tệp, chương trình chỉ lấy các phân tử này. MAE của chúng là 3,0, và các danh sách mười phân tử khác bốc từ cùng cái túi cho từ 1,8 đến 4,5 kJ/mol.

::: check chk:err-numbers
1. Hãy tính ME, MAE, RMSE và trường hợp tệ nhất cho các sai số +4, −4, +1 và −1.
2. Trong @fig:err-which-number có ba câu hỏi xin một con số. Mỗi câu hợp với con số nào trong bốn con số?
3. Một bài báo có ME = MAE = 5,0 kJ/mol. Bạn biết gì về các sai số, và bạn sẽ làm gì với phương pháp ấy?
4. Hai phương pháp có MAE là 3,0 và 3,4 kJ/mol trên cùng 15 phân tử. Bạn cần gì trước khi gọi phương pháp thứ nhất là tốt hơn?
:::

::: figure fig:err-which-number {fig=q2-12-check-which-number width=1}
Ba người với ba câu hỏi. Từ cùng một danh sách sai số, mỗi người cần một con số khác.
:::
