---
title: Máy đo phổ khối lượng
source: content/A3-instrumental-analysis/10-mass-spectrometers/index.md
source_hash: 15fcb30d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:msp-opening-four-rods {fig=a3-10-opening-four-rods width=1}
Bốn thanh kim loại trong một cái ống trống. Một đám ion bay vào từ bên trái. Phía sau các thanh chỉ còn lại một loại.
:::

Bốn thanh kim loại to bằng cây bút chì nằm cạnh nhau trong một cái ống trống. Mỗi thanh mang một điện thế đổi chiều hơn một triệu lần trong một giây. Ở một đầu, một đám ion bay vào, có đến cả nghìn loại. Ở đầu kia chỉ có một loại đi ra.

Không thanh nào chạm vào ion đi qua. Giữa các thanh không có cái rây nào, không có cái lỗ nào vừa đúng cỡ, và không có nam châm. Bạn vặn một cái núm, và loại tiếp theo đi ra.

Bốn thanh ấy chọn bằng cách nào?

Bạn đã biết một thiết bị cân các hạt bằng cách cho chạy đua (@sec:mas-push). Bạn đã đọc những vạch của nó, và bạn biết một phân tử vỡ ra thế nào (@sec:frg-28). Trong tập ấy, thiết bị là cây bút viết ra các phổ. Trong chương này ta mở cái hộp. Ta hỏi mỗi bộ phận làm gì, và nó gây ra điều gì khi nó làm không tốt. Và ta hỏi câu hỏi của tập này: *con số này sẽ là bao nhiêu nếu không có chất ấy?*

Một chất đi cùng ta suốt cả chương: caffeine của trà và cà phê. Đã có người đo các ion của nó, và các con số ấy mở cho tất cả mọi người [@eawagcaffeine]. Muốn đọc chúng, không ai phải đứng gần một cái máy như thế. Bên trong máy có điện áp cao, những bộ phận nóng và khí nén, và chỉ người được đào tạo mới mở nó.

::: figure fig:msp-three-views-mass {fig=a3-10-three-views-mass width=1}
Ba cách nhìn một phép đo. Trong phòng thí nghiệm, một cái hộp xám in ra một danh sách. Trong thế giới của các hạt, các ion bay qua một cái ống trống, và một số đập vào thành ống. Trên giấy, một vạch đứng ở một con số.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao bên trong máy phải trống, và trống đến mức nào;
- đi theo một ion từ giọt chất lỏng đến đầu dò, và gọi tên năm cái hộp trên đường đi của nó;
- tính thời gian của một chuyến bay và khối lượng ứng với thời gian ấy;
- đọc một lượt quét của bốn thanh, và nói ion nào đi qua;
- nói khi nào hai ion là hai ngọn đồi, và điều gì thì không độ phân giải nào cho biết được;
- nói một mảnh thứ hai chứng tỏ điều gì, và một người anh em sinh đôi mang nguyên tử nặng dùng để làm gì;
- chọn một bộ phân tích cho một nhiệm vụ, và nêu lí do.

## Bạn đã sẵn sàng chưa?

1. Một ion mang một điện tích có $m/z = 195$. Một ion thứ hai có cùng khối lượng và mang hai điện tích. Nó đứng ở đâu trong phổ?
2. Một ion mang một điện tích nhận bao nhiêu năng lượng từ hiệu điện thế 1000 V?
3. Khối lượng trung bình của một chất khác khối lượng chính xác của một phân tử chất ấy ở chỗ nào?
4. Quãng đường giữa hai lần va chạm thay đổi thế nào khi áp suất của chất khí giảm còn một phần mười?

Sau đây là các câu trả lời. Câu 1: ở 97,5, vì thiết bị thấy khối lượng tính cho mỗi điện tích (@sec:mas-push). Câu 2: 1000 electronvolt, tức là $1{,}6 \times 10^{-16}$ J. Một electronvolt là năng lượng mà một điện tích nhận được từ một vôn. Câu 3: khối lượng trung bình tính cả mọi đồng vị trong một đám đông. Khối lượng chính xác là tổng cho một phân tử với những đồng vị đã chọn (@def:mas-exact-mass). Câu 4: nó dài gấp mười (@sec:mas-vacuum).

> **Các từ của chương này.** *Nguồn* tạo ra các ion. *Bộ phân tích* phân loại chúng; nó chính là bộ chọn trong năm cái hộp của ta. *Đầu dò* đếm. Mọi khối lượng của ion được viết dưới dạng $m/z$, khối lượng tính bằng u cho mỗi điện tích. *Ngọn đồi* là cái bạn thấy khi nhiều ion đến quanh một con số.

> **Ba loại con số.** Các pic của caffeine là số đo thật, và nguồn được ghi bên cạnh. Các điện áp, thời gian và áp suất là số *tính* cho một thiết bị do chúng tôi chọn. Chỗ nào tín hiệu do chúng tôi đặt ra, trong hình và trong bài có ghi từ "mô hình".

## Dự đoán

Hai ion của caffeine xuất phát cùng một lúc với cùng một năng lượng. Một ion có $m/z = 195$. Ion kia có một nguyên tử carbon nặng và $m/z = 196$. Chúng bay qua một cái ống trống dài một mét, sau một cú đẩy 20 000 V. Chúng đến nơi cách nhau bao lâu?

- khoảng 18 phần nghìn giây
- khoảng 18 phần triệu giây
- khoảng 18 phần tỉ giây
- chúng đến cùng một lúc

Hãy chọn một câu. Sau đó viết ra bạn sẽ đo một thời gian như thế bằng cách nào. Câu trả lời nằm ở @sec:msp-seven-microseconds.
