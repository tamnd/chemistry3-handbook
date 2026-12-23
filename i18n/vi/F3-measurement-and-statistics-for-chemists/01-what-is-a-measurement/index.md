---
title: Phép đo là gì?
source: content/F3-measurement-and-statistics-for-chemists/01-what-is-a-measurement/index.md
source_hash: d528c9c5
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngày 16 tháng 3 năm 1961, một học sinh ở Washington muốn biết giấy của cuốn sách hoá học của mình dày bao nhiêu. Trên tờ phiếu mà em điền chỉ có hai chữ viết tắt của tên, B. G. Em kẹp một phần các trang giữa ngón cái và ngón trỏ, đặt thước ngang qua mép giấy và ghi 12,4 mm. Các trang ấy đi từ số 67 đến số 387, tức là 160 tờ. Vậy một tờ dày 12,4 mm chia cho 160, bằng 0,0775 mm.

::: figure fig:val-opening {fig=f3-01-opening width=1}
Xấp giấy đầu tiên của B. G. bên cây thước, vẽ to hơn thật rất nhiều. Mỗi nét ứng với bốn tờ. Hình dạng là do chúng tôi vẽ, còn hai con số là của em [@youden1984, Table 1].
:::

Rồi em gập sách lại, mở ra ở chỗ khác và làm lại từ đầu. Em làm như vậy bốn lần [@youden1984, page 26]:

| Xấp giấy | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Số tờ | 160 | 209 | 263 | 243 |
| Bề dày của xấp, mm | 12,4 | 16,4 | 20,0 | 18,5 |
| Bề dày của một tờ, mm | 0,0775 | 0,0785 | 0,0760 | 0,0761 |

Lần nào cũng là loại giấy ấy. Các vạch trên thước của em cách nhau 1 mm, và giữa hai vạch xếp vừa mười ba tờ giấy của cuốn sách này. Vậy mà các con số ở hàng cuối đi đến tận một phần mười nghìn của milimét. Trong con số 0,0775 mm, bạn tin được bao nhiêu?

1. Tin tất cả. Xấp giấy đã được đo, số tờ đã được đếm, và phép chia thì không phải là phỏng đoán.
2. Tin chữ số 7 đứng sau hai số không, và có lẽ cả chữ số tiếp theo.
3. Không tin gì cả. Với một cây thước như thế, không ai thấy được một tờ giấy dày bao nhiêu.

Trước khi chọn, hãy nhìn bốn kết quả theo từng chữ số, như trong @fig:val-four-digits.

::: figure fig:val-four-digits {fig=f3-01-four-digits width=0.8}
Bốn kết quả cho một tờ giấy, mỗi chữ số nằm trong một ô riêng. Hai chữ số thập phân đầu giống nhau cả bốn lần. Hai chữ số cuối thì không. Dữ liệu: [@youden1984, Table 1].
:::

Chữ số 7 ở cột thứ hai lần nào cũng có mặt, nên câu trả lời thứ ba đi quá xa. Cây thước quả có tìm ra được điều gì đó về một tờ giấy. Nhưng các chữ số ở hai cột cuối đổi từ xấp này sang xấp khác, và điều đó chống lại câu trả lời thứ nhất. Trên giấy, chúng cũng đen như những chữ số kia. Không chữ số nào báo cho bạn biết rằng nó kém giá trị hơn chữ số bên cạnh.

B. G. là một trong 24 học sinh của lớp, và cả lớp cùng đo một cuốn sách. Lớp đã làm 96 phép đo. Kết quả nhỏ nhất là 0,0466 mm, kết quả lớn nhất là 0,0864 mm. Nếu có người hỏi lớp ấy rằng tờ giấy dày bao nhiêu, họ nên trả lời thế nào?

Trong chương này ta tháo rời một con số đo được. Cái gì đã được so với cái gì? Bề dày nào mới là bề dày muốn nói đến? Thước làm gì với phần nằm giữa hai vạch? Số không của thước có nằm đúng chỗ không? Cuối chương, bạn sẽ viết một kết quả dưới dạng một giá trị kèm một bề rộng, và bạn sẽ biết nên tin những chữ số nào.

## Mục tiêu

Sau chương này bạn có thể:

- tách một kết quả thành các phần: đại lượng, điều kiện, con số, đơn vị và độ không đảm bảo đo;
- đổi đơn vị của một giá trị và nói điều gì vẫn giữ nguyên;
- biến một câu hỏi mơ hồ thành câu hỏi mà một người lạ có thể trả lời bằng một phép đo;
- tìm độ không đảm bảo do bước chia của một thang đo để lại;
- nói hiệu của hai lần cân loại bỏ được sai số nào và giữ lại sai số nào;
- phân biệt sai số, độ không đảm bảo đo và lỗi làm nhầm.

## Bạn đã sẵn sàng chưa?

1. Một chất lỏng có khối lượng 40,0 g và thể tích 50,0 mL. Khối lượng riêng của nó là bao nhiêu? Tập physics3:S9 nói về khối lượng riêng.
2. Viết 0,0775 mm theo micromét. Một milimét có 1000 micromét.
3. Nước trong một ống đong thuỷ tinh đứng cao hơn ở sát thành và thấp hơn ở giữa. Bạn đọc thể tích ở độ cao nào? Tập S23 nói về burette và pipette.
4. $\sqrt{0{,}08}$ nằm giữa hai số nào, tính đến một chữ số thập phân?

Đáp án: 0,800 g/mL; 77,5 µm; ở điểm thấp nhất của mặt cong, với mắt đặt ngang độ cao ấy; giữa 0,2 và 0,3, vì $0{,}2^2 = 0{,}04$ và $0{,}3^2 = 0{,}09$.

## Dự đoán

Bạn đặt một đồng xu lên cân nhà bếp, đọc số hiện rồi lấy đồng xu ra. Bạn làm như vậy bốn mươi lần. Cân chỉ hiện số gam nguyên. Bạn nghĩ trong danh sách của mình sẽ có bao nhiêu con số khác nhau? Và nếu cả bốn mươi số đều như nhau, bạn có biết chính xác khối lượng của đồng xu không? Hãy viết ra cả hai câu trả lời, mỗi câu kèm một lí do.
