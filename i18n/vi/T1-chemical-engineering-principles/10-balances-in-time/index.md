---
title: Cân bằng theo thời gian
source: content/T1-chemical-engineering-principles/10-balances-in-time/index.md
source_hash: 6f8e6629
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:tim-opening-missing-number {fig=t1-10-opening-missing-number width=1}
Hai đồng hồ đo. Một cái chỉ lượng đi vào một cái tháp, cái kia chỉ lượng đi ra. Giữa hai cái có một chỗ trống.
:::

Một buổi sáng tháng 3 năm 2005, người ta bơm đầy một cái tháp trong nhà máy lọc dầu ở Texas City. Mỗi giờ máy bơm đưa vào 132 m³ chất lỏng. Tháp cao bằng một toà nhà mười bảy tầng, và đáng lẽ chỉ có chất lỏng ở chân tháp. Máy bơm chạy suốt ba giờ. Đường ra bị khoá, và có lẽ suốt ba giờ không có gì ra khỏi tháp. Những người trong phòng điều khiển thấy dòng vào trên một màn hình và dòng ra trên một màn hình khác. Đồng hồ thứ hai chỉ sai: nó báo 27 m³ mỗi giờ, dù van đang đóng [@csbtexascity2007].

Hãy nhìn @fig:tim-opening-missing-number. Con số nào còn thiếu? Bạn có cả hai dòng, và một trong hai số ấy còn không đúng. Chừng ấy có đủ không?

Đủ. Đó mới là chỗ cay đắng của câu chuyện. Lấy số 27 của đồng hồ hay lấy số 0 của cái van đóng thì cũng vậy: vào nhiều hơn ra rất xa. Nhưng phải có người làm phép tính. Sáng hôm ấy không màn hình nào làm việc đó. Mục 10.1 kể chuyện kết thúc ra sao, và bạn sẽ tự làm phép tính ấy trong năm dòng.

::: figure fig:tim-three-views-tank {fig=t1-10-three-views-tank width=1}
Một bể nước muối có nước sạch chảy vào. Bạn thấy gì, trong một giọt có gì, và đường cong nói gì.
:::

Mọi chương trước chương này đều ngầm quy ước một điều: bên trong đường bao không có gì thay đổi. Vào bao nhiêu thì ra bấy nhiêu. Bạn đã có tên cho điều ấy, *trạng thái dừng*. Nhưng không nhà máy nào sinh ra đã ở trạng thái dừng. Phải có người mở cái van đầu tiên, lúc bể còn trống. Bồn tắm, căn phòng, ấm đun và ngôi nhà của bạn hầu như không bao giờ ở trạng thái dừng. Vậy bây giờ đến lượt hai chữ *tích lại* (@fig:tim-three-views-tank).

## Mục tiêu

Học xong chương này, bạn có thể:

- nói một lượng chứa thay đổi nhanh đến đâu, khi biết cái gì vào và cái gì ra;
- vẽ mực nước từ hai dòng chảy, trước khi làm bất cứ phép tính nào;
- nói một cái bể cần bao lâu mới sạch, và vì sao "một bể nước mới" là chưa đủ;
- tìm mực nước mà ở đó một cái bể bị rò đứng yên, không cần giải phương trình;
- nói khi nào thì giai đoạn khởi động đã xong;
- đọc ngược một đường cong: từ lượng chứa ra dòng chảy mà không ai đo.

## Bạn đã sẵn sàng chưa?

1. Một cái hộp ở trạng thái dừng. Mỗi phút có 5 kg đi vào. Sau một giờ, bao nhiêu tích lại?
2. $\mathrm{e}^{-1}$ là bao nhiêu, và $\mathrm{e}^{-3}$ là bao nhiêu? Hai chữ số là đủ.
3. Một đại lượng $y$ tuân theo $\mathrm{d}y/\mathrm{d}t = -ky$. Đường cong của nó trông như thế nào?

Đây là các câu trả lời. Câu 1: không có gì. Trạng thái dừng nghĩa là lượng chứa không đổi, dù bao nhiêu chảy qua đi nữa. Câu 2: 0,37 và 0,050. Câu 3: một đường cong lúc đầu giảm nhanh, rồi chậm dần, chậm dần. Trong những khoảng thời gian bằng nhau, nó mất những *phần* bằng nhau: $y = y_0\,\mathrm{e}^{-kt}$ (@eq:req-exp).

> **Tích lại là vào trừ ra.** Bốn số hạng của @sec:mbl-four-terms làm nên cả dòng này: phần tích lại bằng phần đi vào, trừ phần đi ra, cộng phần tạo ra, trừ phần tiêu hao. Trong chương này không có gì phản ứng, trừ trong phổi của mấy người ngồi trong phòng.

> **Độ dốc.** $\mathrm{d}m/\mathrm{d}t$ cho biết $m$ thay đổi nhanh đến đâu tại một thời điểm, chẳng hạn tính bằng kilôgam mỗi giờ. Trên hình vẽ, đó là đường cong dốc đến mức nào ở chỗ ấy.

## Dự đoán

Bạn nằm trong bồn tắm. Vòi đang chảy và lỗ thoát đang mở. Bạn vặn vòi nhỏ lại còn một nửa, và không đụng đến lỗ thoát. Mực nước làm gì: tụt ngay, đứng yên, hay chưa thể nói được?

Hãy viết câu trả lời ra, kèm một câu nêu lí do. Lời giải ở @sec:tim-two-flows.
