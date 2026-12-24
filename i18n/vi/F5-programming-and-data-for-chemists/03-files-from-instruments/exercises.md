---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/exercises.md
source_hash: 7c56e4b2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bài nào cũng chỉ cần bút chì, không bài nào cần máy tính. Với @exr:fil-slipped-column và @exr:fil-two-files, giấy kẻ ô sẽ giúp bạn. Mọi tệp ở đây đều được bịa ra, trừ chỗ nào đề bài nêu nguồn.

## Những bước đầu tiên

::: exercise exr:fil-find-the-separator {level=1 kind=context}
Đây là hai dòng cuối của bốn tệp.

```text
A   12;3,41          B   12,3.41,0.2      C   12  3.41        D   0,5,1,25
    14;3,58              14,3.58,0.2          14  3.58            1,0,1,31
```

(a) Với A, B và C, hãy nói dấu nào đứng giữa các trường và dấu nào là dấu thập phân.

(b) Mỗi tệp trong ba tệp ấy có bao nhiêu cột?

(c) D sai ở đâu? Hãy viết lại hai dòng của nó sao cho ai cũng đọc được.
:::

::: exercise exr:fil-units-from-a-head {level=1 kind=computation}
Phần đầu tệp của một máy dò (detector) ghi như sau, và hàng số đầu tiên là `250;412`.

```text
# time: ms
# signal: mV, behind an amplifier
# gain: 10
time;signal
```

(a) Thời gian tính bằng giây là bao nhiêu?

(b) Bộ khuếch đại làm điện áp lớn gấp mười lần. Bản thân máy dò cho điện áp bao nhiêu?

(c) Trong một tệp khác của cùng người ấy, dòng ghi hệ số khuếch đại (gain) bị thiếu. Bạn có thể sai bao nhiêu lần? Bạn sẽ đặt tên hai cột thế nào để chuyện đó không xảy ra?
:::

::: exercise exr:fil-unpack-a-line {level=1 kind=computation}
Đây là một dòng nén, không có x: `B5K4J1%j3TkN`.

(a) Hãy cắt nó thành từng mẩu, và nói mỗi mẩu là giá trị, bước hay số đếm.

(b) Hãy viết ra mọi số đo.

(c) Dòng nén có bao nhiêu kí tự, và các con số viết thường với một dấu cách ở giữa có bao nhiêu?
:::

::: exercise exr:fil-mean-with-a-gap {level=1 kind=computation}
Bảy phép chuẩn độ đã được lên kế hoạch, và hai chiếc cốc bị rơi. Cột có những trường sau, tính bằng mL: 12,1; 11,8; trống; 12,4; 11,9; trống; 12,3.

(a) Hãy tính trung bình của những gì đã đo.

(b) Một chương trình đọc trường trống thành số không. Nó cho trung bình bao nhiêu?

(c) Làm sao bạn thấy ngay trung bình thứ hai là không thể có, dù không biết về các chỗ trống?
:::

## Thêm một ý nữa

::: exercise exr:fil-a-day-of-milliseconds {level=2 kind=estimation}
Một cảm biến ghi mỗi mili giây một dòng, suốt cả ngày. Một dòng như `43200000;0.4127` có khoảng 16 kí tự, tính cả dấu xuống dòng.

(a) Đó là bao nhiêu dòng?

(b) Tệp lớn bao nhiêu, nếu một kí tự cần một byte?

(c) Bạn cho các dòng chạy qua màn hình, mỗi giây 50 dòng. Bạn phải nhìn bao lâu?

(d) Vậy với tệp này, câu hỏi thứ nhất của @alg:fil-look-first không phải là việc cho mắt. Hai câu nào trong sáu câu hỏi mắt bạn vẫn trả lời được?
:::

::: exercise exr:fil-check-value {level=2 kind=derivation}
Bạn muốn bảo vệ một cột số nguyên bằng cách thêm một con số nữa ở cuối.

(a) Lấy tổng mọi số đo, $S = \sum_i y_i$. Cột là 25, 49, 60, 47. $S$ bằng bao nhiêu? Bây giờ ai đó đổi nhầm chỗ số 49 và số 60. $S$ có nhận ra không?

(b) Thay vào đó, lấy $W = \sum_i i\,y_i$, với $i$ là số thứ tự của hàng. Hãy chứng tỏ rằng $W$ thay đổi một lượng $(j - i)(y_i - y_j)$ nếu số đo ở hàng $i$ và hàng $j$ bị đổi chỗ. Khi nào lượng ấy bằng không?

(c) Hãy tìm hai lỗi xảy ra cùng lúc mà $W$ không nhận ra.

(d) Số của một chất trong danh bạ CAS có một phép kiểm tra như vậy. Hãy đếm các chữ số từ bên phải, không kể chữ số cuối, nhân mỗi chữ số với vị trí 1, 2, 3 và cứ thế của nó, rồi cộng lại. Chữ số cuối của tổng chính là chữ số cuối của số CAS. Hãy thử với nước, 7732-18-5, và với 7723-18-5.
:::

::: exercise exr:fil-mass-spectrum {level=2 kind=data}
@fig:fil-problem-mass-spectrum có đoạn cuối bản ghi của caffeine ở mức chỉnh giữa [@eawagcaffeine]. Mỗi dòng có vị trí, tín hiệu, và tín hiệu so với vạch lớn nhất.

(a) Vạch nào lớn nhất, và các vạch khác lớn bao nhiêu so với nó? Hãy kể ba vạch lớn nhất.

(b) Vạch ở 195,0877 là cả phân tử thêm một proton. Mảnh ở 138,0662 nhẹ hơn bao nhiêu?

(c) Nhóm nào trong các nhóm sau đã rời đi: $\ce{C2HO2}$, $\ce{CHN2O}$, $\ce{C2H3NO}$ hay $\ce{C3H5O}$? Hãy lấy các khối lượng C 12; H 1,00783; N 14,00307 và O 15,99491.

(d) Hãy tính cột thứ ba của dòng 195,0877 từ cột thứ hai. Chương trình ghi tệp này đã làm tròn các con số, hay đã cắt bớt chúng?
:::

::: figure fig:fil-problem-mass-spectrum {fig=f5-03-problem-mass-spectrum width=0.85}
Dùng cho @exr:fil-mass-spectrum. Đoạn cuối của một bản ghi, đúng như trong tệp.
:::

::: exercise exr:fil-two-time-zones {level=2 kind=context}
Hai phòng thí nghiệm làm việc trên cùng một mẫu. Tệp từ Hà Nội có thời điểm `2026-03-28T23:30+07:00`, còn tệp từ Luân Đôn có `2026-03-28T17:10+00:00`. Phần cuối cho biết đồng hồ ở nơi ấy đi trước giờ chung của thế giới bao nhiêu.

(a) Phép đo nào diễn ra trước, và trước bao lâu?

(b) Nếu thiếu phần cuối, bạn sẽ nghĩ gì?

(c) Tệp thứ ba có ngày `08-12-20`. Hãy viết ra ba ngày mà nó có thể là.

(d) Một chương trình xếp các tên tệp như xếp từ ngữ, từ trái sang phải. Hãy xếp các tên `03-02-26`, `12-11-25`, `25-01-26` (ngày, tháng, năm) theo cách ấy. Rồi viết chính những ngày ấy với năm đứng trước, và xếp lại. Bạn nhận thấy gì?
:::

::: exercise exr:fil-your-own-card {level=2 kind=context views=true}
Hãy lấy thứ gần đây nhất mà chính bạn đã đo: thời gian đến trường, chiều cao của một cái cây, nhiệt độ trong tủ lạnh.

(a) Hãy vẽ thứ ấy như bạn đã thấy, với dụng cụ trong tay bạn. Đánh dấu dụng cụ đã chạm vào đâu.

(b) Bên dưới, hãy vẽ điều mà chính dụng cụ cảm thấy hay đếm được. Chẳng hạn, nhiệt kế nhận hơi ấm của thứ tựa vào nó.

(c) Hãy viết con số như nó sẽ nằm trong tệp, và bên cạnh là tấm thẻ: đo gì, mẫu nào, dụng cụ, đơn vị, khi nào, ai đo, chắc đến đâu.

(d) Ô nào của tấm thẻ hôm nay bạn không còn điền được nữa?
:::

::: exercise exr:fil-read-a-loop {level=2 kind=computation}
Đoạn chương trình này phải in ra nhiệt độ cao nhất trong ba nhiệt độ của một tủ đông. Đoạn chữ có các dòng `-18.2`, `-17.9` và `-19.4`.

```go file=examples/F5/cmd/03-check/main.go region=largest
    lines := bufio.NewScanner(strings.NewReader(text))
    largest := 0.0
    for lines.Scan() {
        x, err := strconv.ParseFloat(lines.Text(), 64)
        if err == nil && x > largest {
            largest = x
        }
    }
    fmt.Println(largest)
```

(a) Hãy đi qua vòng lặp ba lần. Sau mỗi lần, `largest` giữ gì?

(b) Chương trình in ra gì, và nó phải in ra gì?

(c) Hãy đổi một dòng để nó đúng với mọi con số.

(d) Chương trình làm gì với một dòng không phải là số? Nó phạm quy tắc nào của @sec:fil-stop?
:::

::: exercise exr:fil-slipped-column {level=2 kind=data views=true}
Ai đó đun một nồi nước và mỗi phút đọc nhiệt kế một lần. Bếp bật lúc 3,0 phút. Một trường trong bảng bị xoá, và cột bên dưới chỗ ấy bị xê dịch. Các con số được bịa ra.

```text
time_min;temp_C
0;
1;21.0
2;21.0
3;21.1
4;21.0
5;25.1
6;29.0
7;33.1
8;37.0
;41.1
```

(a) Chương trình đọc nghiêm ngặt có từ chối tệp này không?

(b) Hãy vẽ các điểm đúng như trong bảng. Nước bắt đầu ấm lên khi nào? Hãy so với lúc bật bếp.

(c) Cột nào đã xê dịch, và mấy dòng? Hãy viết bảng đã sửa.

(d) Hãy vẽ cái nồi hai lần: lúc 3,0 phút, và lúc 5,0 phút với các mũi tên cho năng lượng đi vào. Bảng nào trong hai bảng khớp với hình vẽ của bạn?
:::

## Xa hơn một bước

::: exercise exr:fil-when-does-packing-lose {level=3 kind=derivation}
Một cột có $N$ số nguyên, mỗi số có $d$ chữ số. Các bước giữa chúng có $s$ chữ số.

(a) Cần bao nhiêu kí tự cho các con số viết thường với một dấu cách trước mỗi số, cho dạng ép sát không có dấu cách, và cho các bước? Có thể không tính giá trị đầu tiên và các dấu `S` đến `s`.

(b) Một phổ có 4000 số đo bốn chữ số, và phần lớn các bước có hai chữ số. Mỗi dạng cần bao nhiêu kí tự?

(c) Hãy tìm ba số đo mà các bước cần nhiều kí tự hơn các giá trị ép sát.

(d) Một cảm biến có nhiễu. Hai số cạnh nhau chênh khoảng 300, dù trong mẫu không có gì thay đổi, và mọi số đo đều nằm gần 5000. Bây giờ cách nén bằng bước tiết kiệm được bao nhiêu? Trước khi lưu tệp bạn sẽ làm gì, và vì thế mất gì?
:::

::: exercise exr:fil-three-kinds {level=3 kind=computation}
Bản tiêu chuẩn cho phép nhiều cách viết cùng những số đo đứng sau x. Đây là ba dòng có x = 4000.

```text
4000 12 15 -3
4000+12+15-3
4000A2A5c
```

(a) Hãy chứng tỏ rằng cả ba nói về cùng những số đo.

(b) Hãy viết các quy tắc, không quá năm, để một chương trình đọc biết mỗi con số bắt đầu ở đâu. Trong cả ba dòng, x được viết thường.

(c) Trong tệp thứ tư có `4000E2`. Nhiều chương trình đọc nó thành một luỹ thừa của mười, 4000 nhân 100. Ở đây nó là gì?

(d) Ở chỗ khác, bản tiêu chuẩn vẫn cho phép luỹ thừa của mười, và viết nó với một dấu cùng hai chữ số, như trong `4.0E+02`. Vì sao dấu ấy giúp được chương trình đọc?
:::

::: exercise exr:fil-two-files {level=3 kind=data}
Hai người đo độ hấp thụ của *cùng một* dung dịch. Tệp của họ ở trong @fig:fil-problem-two-files, và các con số được bịa ra.

| Bước sóng, nm | 500 | 520 | 540 | 560 | 580 |
| --- | --: | --: | --: | --: | --: |
| Tệp A | 0,120 | 0,310 | 0,460 | 0,380 | 0,150 |
| Tệp B | 0,080 | 0,175 | 0,250 | 0,210 | 0,095 |

(a) B có bằng một nửa A không? B có luôn thấp hơn A cùng một lượng không?

(b) Hãy vẽ B theo A. Tìm độ dốc và chỗ đường thẳng gặp trục.

(c) Độ hấp thụ tỉ lệ với độ dài quãng đường đi qua dung dịch (@eq:sol-beer-lambert). Điều gì có thể đã tạo ra độ dốc, và điều gì tạo ra phần không đổi?

(d) Phần đầu của hai tệp thiếu hai dòng nào? Tệp nào sai?
:::

::: figure fig:fil-problem-two-files {fig=f5-03-problem-two-files width=0.9}
Dùng cho @exr:fil-two-files. Một dung dịch, hai tệp. Các con số được bịa ra.
:::

::: exercise exr:fil-sixteen-to-eight {level=3 kind=derivation}
Một thiết bị phân biệt được $2^{16}$ độ cao giữa độ hấp thụ 0 và 2. Để đỡ tốn chỗ, ai đó chỉ lưu 8 trong 16 bit, nên chỉ còn $2^{8}$ độ cao.

(a) Trong mỗi trường hợp, một nấc lớn bao nhiêu?

(b) Mỗi số đo được đưa về nấc gần nhất. Hãy chứng tỏ rằng nó sai nhiều nhất nửa nấc, và tính ra cho cả hai trường hợp.

(c) Lần đo `vo201` đi từ 0,0534 đến 0,1598 trong 133 số đo. Với 8 bit còn lại bao nhiêu giá trị khác nhau? Hãy vẽ phác xem đường cong trông ra sao.

(d) Bạn cũng có thể chỉ rải 256 độ cao trong khoảng từ 0,05 đến 0,17. Khi ấy phần đầu phải ghi gì? Chuyện gì xảy ra với số đo 0,217?
:::

::: exercise exr:fil-missing-unit {level=3 kind=context}
Trong bảng của một bài báo cũ có một cột tên là $k$, và trong đó có giá trị 4,2. Không có đơn vị nào. Phần lời nói rằng phản ứng là bậc nhất và "một nửa đã hết sau khoảng mười phút". Các con số được bịa ra.

(a) Với phản ứng bậc nhất, thời gian để còn một nửa là $0{,}693/k$. Hãy thử các đơn vị 1/s, 1/min và 1/h. Đơn vị nào khớp?

(b) Một bài báo khác ghi tên cột là $10^3 k$, tính bằng 1/s, và giá trị ở đó cũng là 4,2. $k$ bằng bao nhiêu, và thời gian để còn một nửa là bao nhiêu?

(c) Bạn đưa giá trị đầu vào bảng của mình. Bạn viết gì vào ô đơn vị, và viết gì lên tấm thẻ?

(d) Nếu thiếu câu về mười phút, bạn có thể thử câu trả lời của mình bằng cách nào?
:::
