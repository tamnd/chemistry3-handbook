---
title: Bài tập
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/exercises.md
source_hash: 2ddff57a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên, hai sao cần hai ý. Ba sao có thể mất cả buổi tối, và mỗi bài như vậy có một gợi ý ở phần lời giải. Trước khi tính một độ phân tán, hãy nhìn các số đọc và phỏng đoán nó. Cứ qua mỗi bài thì phỏng đoán lại tốt hơn, và nó báo cho bạn biết khi ngón tay bấm nhầm trên máy tính.

## Những bước đầu tiên

::: exercise exr:sca-five-titres {level=1 kind=computation}
Năm lần chuẩn độ cùng một dung dịch cần 10,12; 10,15; 10,11; 10,18 và 10,14 mL. Hãy tính tay trung bình và độ lệch chuẩn. Thường thì lần chuẩn độ thứ sáu có thể nằm cách trung bình bao xa?
:::

::: exercise exr:sca-which-is-wider {level=1 kind=data}
@fig:sca-problem-which-is-wider có ba biểu đồ tần số, mỗi biểu đồ 40 số đọc. Cả ba có trung bình là 7. Hãy xếp chúng theo thứ tự, độ lệch chuẩn nhỏ nhất đứng trước. Không cần tính gì. Hãy nói bạn đã nhìn vào đâu.
:::

::: figure fig:sca-problem-which-is-wider {fig=f3-03-problem-which-is-wider width=1}
Cho @exr:sca-which-is-wider. Ba bộ, mỗi bộ 40 số đọc, có cùng trung bình. Các ngăn rộng 1, và các con số do chúng tôi đặt ra.
:::

::: exercise exr:sca-outside-two {level=1 kind=computation}
Một phương pháp cho các số đọc theo hình chuông. Bạn lấy 60 số đọc. Bạn chờ đợi bao nhiêu số đọc nằm cách trung bình hơn hai độ lệch chuẩn, và bao nhiêu nằm cách hơn ba? Bạn thấy năm số đọc vượt quá hai. Bạn có gọi người giúp không?
:::

::: exercise exr:sca-third-of-s {level=1 kind=computation}
Bạn cần bao nhiêu số đọc để trung bình tốt đến một phần ba $s$, và bao nhiêu để tốt đến một phần mười $s$? Một lần đọc mất 6 phút. Mỗi kế hoạch trong hai kế hoạch này tốn của bạn bao nhiêu thời gian?
:::

## Hai ý cùng một lúc

::: exercise exr:sca-without-the-lone {level=2 kind=data}
Hãy bỏ kết quả lẻ loi 0,082 của thanh kim loại ra. 100 kết quả cộng lại được 6,776 phần trăm, và tổng bình phương các khoảng cách của chúng là 912,24 theo đơn vị $(0{,}001\ \%)^2$. Tìm trung bình và độ lệch chuẩn của 99 kết quả còn lại. Bạn không cần đến danh sách. Kết quả lẻ loi nằm cách trung bình mới bao nhiêu lần $s$ mới? Hãy tìm nó trong @fig:sca-magnesium-and-the-bell.
:::

::: exercise exr:sca-digits {level=2 kind=derivation}
Ở chữ số cuối của một số hiện, cả mười chữ số từ 0 đến 9 có khả năng như nhau. Hãy chỉ ra rằng độ lệch chuẩn của chúng là $\sqrt{8{,}25}$. Vì sao ở đây bạn chia cho 10 chứ không chia cho 9?
:::

::: exercise exr:sca-class-of-paper {level=2 kind=data}
Trong một lớp học, 23 học sinh đo độ dày tờ giấy của cùng một quyển sách, mỗi người bốn lần [@youden1984, Table 2]. @fig:sca-problem-class-of-paper có 92 kết quả ấy. Độ lệch chuẩn của chúng là 0,0038 mm. 23 trung bình của bốn lần đo có độ lệch chuẩn 0,0032 mm. Định luật ở @sec:the-mean-of-many nói trước bao nhiêu cho các trung bình? Bốn kết quả của một học sinh có chung điều gì?
:::

::: figure fig:sca-problem-class-of-paper {fig=f3-03-problem-class-of-paper width=0.8}
Cho @exr:sca-class-of-paper. Độ dày của một tờ giấy, do 23 học sinh đo 92 lần. Các ngăn rộng 0,002 mm. Học sinh thứ hai mươi tư không được tính vào đây, vì một lần đọc của bạn ấy là nhầm lẫn lớn. Số liệu: [@youden1984, Table 2].
:::

::: exercise exr:sca-three-value-world {level=2 kind=derivation}
Hãy dựng thế giới lớn hơn kế tiếp. Mỗi số đọc là 0, 1 hoặc 2, và cả ba có khả năng như nhau. Viết ra cả chín mẫu gồm hai số đọc và tính $s^2$ cho từng mẫu. Hãy chỉ ra rằng trung bình của chín giá trị ấy đúng bằng trung bình thật của bình phương khoảng cách. Bạn được gì nếu chia cho $N$?
:::

::: exercise exr:sca-means-of-ten {level=2 kind=computation}
Trong một nhà máy, một cái máy cân mỗi lần mười viên thuốc và chỉ in ra trung bình của chúng. Các trung bình in ra phân tán 1,5 mg. Từng viên thuốc phân tán bao nhiêu? Bạn đã giả định điều gì, và trong nhà máy thì giả định ấy có thể sai ở đâu?
:::

::: exercise exr:sca-range-of-ten {level=2 kind=estimation views=true}
@fig:sca-problem-range-of-ten vẽ mười kết quả của thanh kim loại. Hãy ước lượng độ lệch chuẩn của chúng bằng thước kẻ, không dùng máy tính. (Với mười số đọc theo hình chuông, khoảng cách từ số thấp nhất đến số cao nhất bằng khoảng ba độ lệch chuẩn.) Sau đó tính $s$ từ các con số rồi so sánh. Đó là mười kết quả đầu tiên, ở đầu chương.
:::

::: figure fig:sca-problem-range-of-ten {fig=f3-03-problem-range-of-ten width=0.8}
Cho @exr:sca-range-of-ten. Mười kết quả của khúc 1 trong vòng đầu. Số liệu: [@youden1984, Table 6].
:::

::: exercise exr:sca-which-crowd {level=2 kind=data views=true}
Một bài báo viết "thể tích là 5,0 ± 0,1 mL, từ 20 số đọc", và không giải thích dấu ±. @fig:sca-problem-which-crowd có ba đám đông, mỗi đám 20 số đọc. Đám nào khớp với bài báo nếu 0,1 mL là độ lệch chuẩn $s$? Đám nào khớp nếu 0,1 mL là $s/\sqrt{N}$? Đáng ra bài báo phải viết thế nào?
:::

::: figure fig:sca-problem-which-crowd {fig=f3-03-problem-which-crowd width=0.85}
Cho @exr:sca-which-crowd. Ba đám đông, mỗi đám 20 số đọc, trên cùng một thang đo, tính bằng mL. Các con số do chúng tôi đặt ra. Mỗi chấm là một số đọc.
:::

## Cho một buổi tối dài

::: exercise exr:sca-two-hills {level=3 kind=data}
Người ta đổ hai túi đồng xu vào nhau. Trong mỗi túi, các khối lượng theo hình chuông với cùng một $s$, và hai trung bình cách nhau một khoảng $D$. @fig:sca-problem-two-hills vẽ hỗn hợp ấy với ba giá trị của $D$. Từ $D$ nào trở đi thì bạn thấy hai ngọn đồi? Hãy tìm bằng lập luận, đừng chỉ nhìn hình. Sau đó xem gói 3 và gói 4 của @fig:sca-eight-packages, ở đó một đồng xu phân tán 0,034 g. Biểu đồ tần số của hai gói này gộp lại có hai ngọn đồi không?
:::

::: figure fig:sca-problem-two-hills {fig=f3-03-problem-two-hills width=1}
Cho @exr:sca-two-hills. Hai hình chuông rộng như nhau và tổng của chúng, với ba khoảng cách $D$ giữa hai trung bình.
:::

::: exercise exr:sca-least-squares {level=3 kind=derivation}
Hãy chỉ ra rằng với mọi số $a$
$$ \sum_{i=1}^{N} (x_i - a)^2 = \sum_{i=1}^{N} (x_i - \bar{x})^2 + N\,(\bar{x} - a)^2. $$
Điều này nói gì về đường cong trong @fig:sca-sample-mean-is-too-near? Hãy dùng nó để từ số 18 tìm ra số 25,7 của hình ấy.
:::

::: exercise exr:sca-short-ruler {level=3 kind=context}
Một lớp học đo chiều dài một cái bàn 400 lần. Các số đọc phân tán 2 mm, và cả lớp báo cáo $1200{,}3 \pm 0{,}1$ mm. Ai cũng dùng cùng một cây thước gỗ 1 m, và về sau có người phát hiện nó ngắn mất 1 mm. Trung bình cách giá trị thật bao xa, và lệch về phía nào? Từ bao nhiêu số đọc trở đi thì làm thêm việc cùng kiểu không còn đáng công nữa? Hãy viết một câu mà lớp ấy đáng ra phải thêm vào báo cáo.
:::

::: exercise exr:sca-how-many-tosses {level=3 kind=estimation}
Bạn muốn chỉ ra rằng đồng xu ngửa trong một nửa số lần tung, và muốn tỉ phần ngửa tốt đến 0,01. Bạn cần tung bao nhiêu lần, và phải ngồi đó bao lâu? Bao nhiêu lần cho 0,001? Hãy bắt đầu từ độ phân tán của một lần tung, nếu ngửa tính là 1 và sấp tính là 0.
:::

::: exercise exr:sca-share-of-the-package {level=3 kind=data}
Bên trong gói của nó, từng đồng xu phân tán 0,034 g, còn các gói khác nhau $s_g = 0{,}0073$ g. Trong độ phân tán của một đồng xu, tính theo bình phương, phần đến từ gói là bao nhiêu? Bạn cân $N$ đồng xu của cùng một gói. Từ $N$ nào trở đi thì gói quan trọng hơn các đồng xu? Từ đó trở đi, bạn dùng thời gian của mình vào việc gì?
:::

::: exercise exr:sca-two-and-zero {level=3 kind=context}
Một báo cáo viết: "Nitrate trong giếng là 31 mg/L ($N = 2$, $s = 0$)." Số hiện chỉ có số miligam nguyên trong một lít. Từ những giếng khác, bạn biết phương pháp này phân tán 2 mg/L. Hai số đọc trùng nhau do tình cờ có thường xảy ra không? Bạn sẽ viết gì thay cho $s = 0$? Giới hạn cho nước uống trong bài này là 35 mg/L. Bạn có nói cái giếng ấy an toàn không?
:::
