---
title: Một cốc nước trong một giờ
source: content/F5-programming-and-data-for-chemists/05-fitting/06-a-cup-for-an-hour.md
source_hash: bf4e7b76
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cốc nước ấm đặt trên bàn chẳng làm gì cả, và vì thế nó là một bệnh nhân ngoan. Nó nguội đi trong một giờ, còn bạn chỉ cần thỉnh thoảng nhìn nó. Ai cũng biết nó phải đi theo đường cong nào. Một vật ấm mất nhiệt nhanh hơn khi nó ấm hơn căn phòng nhiều, nên chênh lệch với căn phòng giảm dần như một phân rã. Isaac Newton đã nghĩ ra điều này. Cốc nước của bạn có biết không?

## Cốc nước {#sec:cur-the-cup}

**Chưa có người nào làm thử.** Các con số ở phía dưới là số tính ra, và chưa ai làm bài thực hành này. Nếu bạn làm, cốc nước của bạn đáng giá hơn bảng số của chúng tôi.

:::: lab lab:cur-cup-for-an-hour (Một cốc nước trong một giờ) {kind=activity kit=kitchen,measuring adult=true materials="warm-water 250 mL, water, thermometer 1 piece"}

Bài thực hành này dành cho mọi người từ mười tuổi trở lên. Bạn cần nước ấm từ vòi, không quá 50 °C, một cốc nặng không dễ đổ, một nhiệt kế nhà bếp có que đo bằng kim loại và màn hình số, một cái khay, một đồng hồ, giấy và bút chì. Bài này kéo dài một giờ mười lăm phút, và phần lớn thời gian là chờ.

::: safety

- **Nước:** không quá 50 °C, vì nước nóng hơn làm bỏng da. Nước lấy từ vòi, không dùng ấm đun, bếp hay ngọn lửa nào. Người lớn rót nước vào cốc, và nhiệt kế vào nước trước mọi bàn tay.
- **Trẻ nhỏ:** trong phòng không có trẻ dưới sáu tuổi, trừ khi có một người lớn chỉ lo trông em bé.
- **Cốc:** cốc đứng trên khay, không đặt ở mép bàn. Nếu cốc vỡ, người lớn nhặt mảnh vỡ bằng găng tay dày hoặc bằng chổi và hót rác. Không ai đi chân trần ở đó cho đến khi dọn xong.
- **Máy tính và dây điện:** để ở một bàn khác, vì nước và điện không đi cùng nhau.
- **Nhiệt kế:** loại có que đo bằng kim loại, vì thuỷ tinh có thể vỡ trong cốc, và không bao giờ dùng nhiệt kế thuỷ ngân. Nắp ngăn pin luôn đóng. Làm xong, cất nhiệt kế ở nơi trẻ nhỏ không với tới. Một viên pin nuốt phải có thể gây thương tích nặng trong vòng hai giờ [@poisoncontrolbattery2026]. Hãy gọi số cấp cứu ngay (ở Việt Nam là 115, nếu không được thì 113), và không gây nôn.
- **Vứt bỏ:** đổ nước vào bồn rửa. Không ai uống nước này.
- **Nếu có chuyện không ổn:** để chỗ bỏng dưới vòi nước mát đang chảy trong 20 phút, và hỏi bác sĩ nếu vết bỏng lớn hoặc có phỏng nước [@nhsburns2026]. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113.

:::

**Chuẩn bị.**

1. Tìm số cấp cứu ở nước bạn và ghi vào đây trước khi bắt đầu: ______
2. Đặt nhiệt kế cạnh cốc không trong mười phút. Số nó chỉ là nhiệt độ của căn phòng. Ghi lại số ấy.
3. Kẻ một bảng có hai cột, thời gian tính bằng phút và nhiệt độ tính bằng °C. Viết trước các thời điểm: mỗi nửa phút cho đến phút 5, sau đó mỗi hai phút cho đến phút 60.
4. Đặt cốc lên khay, tránh nắng, gió và lò sưởi. Người lớn mở vòi nước lạnh trước rồi vặn cho ấm dần từng chút một. Người lớn chỉ nhúng đầu que đo vào nước, và rót đầy cốc khi nhiệt kế chỉ từ 40 đến 50 °C.

**Đo.**

5. Đặt que đo vào giữa cốc nước, tựa vào miệng cốc để nó tự đứng. Bấm đồng hồ.
6. Đọc nhiệt độ ở từng thời điểm trong bảng. Trước mỗi lần đọc, khuấy một vòng bằng que đo, lần nào cũng khuấy như nhau.
7. Đừng thổi, đừng rót thêm nước, và đừng xê dịch cốc. Nếu lỡ một thời điểm, hãy để trống ô ấy. Đừng điền vào sau theo trí nhớ.
8. Cuối cùng, đọc lại nhiệt độ của căn phòng một lần nữa.

::::

::: figure fig:cur-lab-cup {fig=f5-05-lab-cup width=1}
Bàn thực hành: cốc trên khay với que đo bên trong, đồng hồ, và tờ giấy đã viết sẵn các thời điểm.
:::

**Khớp nó.** Gõ hai cột số của bạn vào một tệp giống như `examples/F5/data/05-cup.csv`, với `t_min,temp_C` ở dòng đầu. Sau đó viết nhiệt độ căn phòng của bạn vào chương trình `05-cup` và cho nó tên tệp của bạn. Chương trình khớp ba mô hình.

```go file=examples/F5/cmd/05-cup/main.go region=models
known := func(p []float64, t float64) float64 {
    return room + p[0]*math.Exp(-p[1]*t)
}
free := func(p []float64, t float64) float64 {
    return p[2] + p[0]*math.Exp(-p[1]*t)
}
second := func(p []float64, t float64) float64 {
    return room + p[0]*math.Exp(-p[1]*t) + p[2]*math.Exp(-p[3]*t)
}
```

Mô hình thứ nhất là cốc nước của Newton: đã biết nhiệt độ căn phòng, và một hằng số lo hết mọi việc. Ở mô hình thứ hai, chương trình được tự chọn nhiệt độ cuối. Mô hình thứ ba có thêm một phần mất nhiệt thứ hai, nhanh hơn, cho những phút đầu.

Nếu không có máy tính, hãy làm bằng bút chì. Với mỗi số đo, lấy chênh lệch với căn phòng, tìm logarit của nó, rồi vẽ theo thời gian. Đặt thước dọc theo bốn mươi phút cuối. Năm phút đầu có nằm trên cùng đường thẳng ấy không?

**Chúng tôi dự đoán điều gì.** Bảng số của chúng tôi được tính cho một căn phòng 21 °C và một cốc nước bắt đầu ở 46 °C. Nó không phải số đo. Trong những phút đầu, một ít nhiệt đi vào thành cốc còn lạnh, và nước ấm mất nhiều hơn phần của Newton vì nó bốc hơi. Với một bảng như vậy, chương trình in ra ba dòng, lần lượt cho căn phòng đã biết, căn phòng tự do và phần mất nhiệt thứ hai:

```text
$ go run ./F5/cmd/05-cup
room known   22.7 ± 0.2  0.0187 ± 0.0004  typical miss 0.57
room free    18 ± 0.6  0.0296 ± 0.002  26.2 ± 0.7  typical miss 0.44
second loss  21.6 ± 0.05  0.0171 ± 8e-05  3.33 ± 0.07  0.524 ± 0.02  typical miss 0.07
```

::: figure fig:cur-lab-two-laws {fig=f5-05-lab-cup-two-laws width=1}
Một cốc nước tính ra. Bên trái là nhiệt độ cùng với đường cong của Newton, bên phải là logarit của chênh lệch với căn phòng. Đường này cong ở những phút đầu. Không phải số đo.
:::

Hãy đọc kĩ hàng thứ hai. Khi được tự chọn mức cuối, chương trình tìm ra một phép khớp tốt hơn, và nó chọn một căn phòng 26,2 °C. Nhiệt kế của bạn thì nói 21. Vậy mô hình đã bẻ cong một con số mà bạn biết, để giấu một chỗ sai mà nó không gọi tên được. Số ± là 0,7 và chẳng cảnh báo gì. Đó là lí do chính đáng để giữ cố định một số khi bạn đã đo nó.

Hàng thứ ba lệch chưa đến một phần mười độ, ít hơn mức mà một nhiệt kế nhà bếp chỉ ra được. Nhưng ngay cả đây cũng chưa phải là toàn bộ sự thật, vì bảng số được tính bằng một định luật khác với định luật trong mô hình. Mô hình đủ tốt cho những dữ liệu này. Một phép khớp chỉ nói được chừng ấy.

**Ba câu hỏi cho đường cong của chính bạn.** Đường qua các logarit có cong ở lúc đầu không, và trong bao nhiêu phút? Khi được phép chọn, chương trình của bạn chọn căn phòng nào? Và phần còn lại là gì, một mớ lộn xộn hay một hình vòng cung?

**Không thành công?** Nếu nhiệt độ nhảy lên nhảy xuống, có lẽ bạn chưa khuấy nước như nhau ở mỗi lần đọc. Nếu nó giảm nhanh hơn của chúng tôi nhiều, hãy tìm xem có gió lùa không, hay cốc có phải là cốc kim loại mỏng không. Nếu nó đứng yên ở những số đo đầu, nhiệt kế của bạn chậm: hãy chờ nửa phút sau khi nhúng nó vào rồi mới bắt đầu.

**Thay đổi một điều.** Làm lại với cùng khung an toàn, và người lớn lại rót nước vào cốc. Lần này hãy đậy một cái đĩa nhỏ lên cốc, chừa một khe cho que đo. Hằng số nào thay đổi nhiều hơn, hằng số chậm hay hằng số nhanh? Hãy nói dự đoán của bạn trước.

## Hằng số đầu tiên của bạn {#sec:cur-your-first-constant}

Năm 1921, Farrington Daniels và Elmer Johnston công bố một bảng số. Một chất khí, dinitrogen pentoxide (đinitơ pentaoxit), phân huỷ thành những khí khác ở 55 °C, và áp suất trong bình kín tăng lên [@daniels1921]. Chất khí này theo định luật bậc một trên gần suốt chặng của nó. Bạn đã thấy lần đo này ở P4. Bây giờ bạn lấy hằng số của nó ra khỏi bảng bằng chương trình của chính mình.

::: lab lab:cur-your-first-constant (Hằng số đầu tiên của bạn từ một bảng số thật) {kind=data data=daniels-johnston-1921}
**Bài thực hành trên giấy.** Bạn làm việc với những con số đã in năm 1921, ngoài ra không có gì khác. Bạn cần một máy tính bỏ túi, hoặc chương trình `05-pressure`.

1. Trước hết, chương trình mở tệp của cẩm nang, `data/P2/daniels-johnston-1921/extract/run-26.csv`, rồi dừng lại. Hãy đọc thông báo của nó, và nói xem nó muốn gì ở bạn.

```text
$ go run ./F5/cmd/05-pressure
../data/P2/daniels-johnston-1921/extract/run-26.csv: line 18, column 1: found "inf", and a number was expected
16 readings
```

2. Dòng cuối của tệp ấy có áp suất ứng với thời gian "vô hạn", 331,3 mmHg. Số này thuộc về lúc phản ứng kết thúc, không phải số đo ở một thời điểm nào. Vì vậy chương trình lấy một bản sao không có dòng này, `examples/F5/data/05-run-26.csv`, và giữ con số ấy riêng ra. Còn lại bao nhiêu số đo?
3. Cột số trong tệp là áp suất $p$ của phần khí đã phản ứng. Phần còn lại là $331{,}3 - p$. Ở phút thứ 7, $p$ là 151,9 mmHg, và ở phút thứ 8 là 168,0. Một nửa của 331,3 là 165,7. Từ đó hãy đọc ra chu kì bán huỷ, và tính một giá trị đầu cho $k$.
4. Chương trình khớp cả đường thẳng qua các logarit lẫn đường cong. Hãy so sánh hai hằng số.

```text
line of logarithms: k 0.0900, uncertainty 0.0003 per minute
curve:              k 0.0914, uncertainty 0.0002 per minute
largest miss of the curve: -0.8 mmHg
```

5. Các tác giả đưa ra 0,00150 mỗi giây ở nhiệt độ này. Hãy đổi thành hằng số mỗi phút. Giá trị nào trong hai giá trị của bạn gần hơn?
:::

Đây là đoạn chương trình cho thấy cả hai phép khớp. Hai giá trị đầu của đường cong lấy từ câu 3.

```go file=examples/F5/cmd/05-pressure/main.go region=two
left, logs := []float64{}, []float64{}
for _, p := range gone {
    left = append(left, atStart-p)
    logs = append(logs, math.Log(atStart-p))
}
straight := func(p []float64, t float64) float64 { return p[0] - p[1]*t }
fading := func(p []float64, t float64) float64 { return p[0] * math.Exp(-p[1]*t) }
line, err := fit.Fit(straight, t, logs, []float64{5.8, 0.09})
if err != nil {
    fmt.Println(err)
    return
}
curve, err := fit.Fit(fading, t, left, []float64{331, 0.09})
if err != nil {
    fmt.Println(err)
    return
}
```

**Bạn nên tìm thấy gì.** Có 16 số đo. Theo đồng hồ của bảng, chu kì bán huỷ khoảng 7,9 phút, nên $k$ bắt đầu gần 0,09. Đường thẳng cho $0{,}0900 \pm 0{,}0003$ mỗi phút, còn đường cong cho $0{,}0914 \pm 0{,}0002$. Hằng số của các tác giả là $0{,}00150 \times 60 = 0{,}0900$ mỗi phút, bằng số của đường thẳng.

Vậy ai đúng? Hai giá trị khác nhau khoảng bốn lần độ không đảm bảo chung của chúng, thế mà chúng đến từ cùng 16 con số. Không số ± nào sai cả. Mỗi số trả lời câu hỏi của riêng mình, và câu hỏi là: các điểm giữ chắc con số này đến đâu, *nếu mọi điểm đều tự do và mọi sai số đều như nhau*? Đường thẳng qua các logarit tin điều đó về các logarit, còn đường cong tin điều đó về các áp suất. Không thể đúng cả hai.

Về các điểm này còn có điều phải biết thêm, và một bản báo cáo thật thà thì nói ra. Các tác giả đã vẽ tay một đường cong trơn qua các số đo của mình, rồi lấy áp suất trong bảng từ đường cong ấy. Vì thế các điểm nhảy múa ít hơn số đo thật, và số ± nào cũng quá nhỏ. Con số 331,3 mmHg lúc đầu cũng không phải là số đo. Họ tính nó từ áp suất lúc cuối. Nếu nó sai 1 mmHg, đường cong cho 0,0922 hoặc 0,0905 thay vì 0,0914. Một con số này xê dịch hằng số nhiều hơn toàn bộ độ phân tán của các điểm. Để mức cuối tự do thì được $0{,}0923 \pm 0{,}0003$, với mức cuối $330{,}2 \pm 0{,}3$ mmHg.

Bạn sẽ viết gì vào sổ? Chúng tôi sẽ viết $k = 0{,}091 \pm 0{,}001$ mỗi phút ở 55 °C, kèm một câu về áp suất cuối. P4 kể phần còn lại của câu chuyện này (@ex:hon-four-ways).

## Sáu câu hỏi cho một phép khớp {#sec:cur-six-questions}

Bạn sẽ đọc nhiều phép khớp hơn số phép khớp bạn làm. Phần lớn chúng nằm trong các bài báo và báo cáo, dưới dạng một con số có dấu ± và một đường cong với vài điểm. Sáu câu hỏi này vừa trên một tấm thẻ.

1. Mô hình nào, và bao nhiêu số tự do?
2. Cuộc đi bắt đầu ở đâu, và các giá trị đầu khác có kết thúc ở cùng chỗ ấy không?
3. Phần còn lại là gì: một mớ lộn xộn hay một hình dạng?
4. Độ lệch điển hình lớn bao nhiêu, và một số đo đúng đến đâu?
5. Những số nào được giữ cố định, và những số nào ràng buộc với nhau?
6. Dấu ± chứa những gì: các điểm của một lần đo, hay nhiều lần đo?

::: check chk:a-cup-for-an-hour
1. Chương trình trong bài thực hành chọn một căn phòng 26,2 °C. Vì sao đó không phải là lí do để mua nhiệt kế mới?
2. Trong năm phút đầu, bạn đọc mỗi nửa phút, và sau đó mỗi hai phút. Vì sao không đọc mỗi hai phút ngay từ đầu?
3. Với lần đo 26, khoảng ± của đường thẳng qua các logarit và khoảng ± của đường cong không chạm nhau. Hãy nêu một lí do.
4. Một bản báo cáo viết: "$k = 0{,}0914 \pm 0{,}0002$ mỗi phút, $r^2 = 0{,}99997$." Câu nào trong sáu câu hỏi chưa có câu trả lời?
:::
