---
title: Hai bản báo cáo và một cây bút đỏ
source: content/P9-photochemistry/05-counting-the-photons/09-two-reports-and-a-red-pen.md
source_hash: de019419
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn là người đọc bài báo trước khi nó được in. Trên bàn bạn có hai bản báo cáo. Ở bản nào cũng có người đã làm cẩn thận và quên *một* điều. Không ai đo các con số này. Chúng tôi tự nghĩ ra chúng cho bạn, nên ta biết giá trị đúng. Bạn cần một cây bút chì, tốt hơn là bút đỏ, và một máy tính bỏ túi.

## Câu hỏi {#sec:qyd-reports-question}

*Bạn có tìm được chỗ hiệu chỉnh còn thiếu, sửa lại hiệu suất và viết nó sao cho không ai phải đoán không?*

**Bản báo cáo 1.** *Chúng tôi chiếu sáng hai cuvette cùng loại, cái này sau cái kia, mỗi cái mười phút, bằng ánh sáng 365 nm. Ngọn đèn không thay đổi. Chất chuẩn R có hiệu suất 0,60 ± 0,03 ở 365 nm. Sau đó chúng tôi đếm các phân tử sản phẩm.*

| Cuvette | Độ hấp thụ ở 365 nm | Sản phẩm, µmol |
| --- | ---: | ---: |
| chất chuẩn R | 2,00 | 3,00 ± 0,06 |
| chất S | 0,25 | 0,55 ± 0,01 |

Table: Bản báo cáo 1, tự nghĩ ra.

*Hiệu suất của S là $0{,}60 \times 0{,}55/3{,}00 = 0{,}11$.*

**Bản báo cáo 2.** *Một dung dịch đặc của chất T nhận toàn bộ ánh sáng 365 nm. Chính chất chuẩn R cho chúng tôi biết đó là bao nhiêu photon. Chúng tôi dừng lại ba lần và đếm sản phẩm P. Trong khi T phản ứng, dung dịch chuyển từ nhạt sang vàng đậm.*

| Thời gian, phút | Photon bị hấp thụ, µmol | Sản phẩm P, µmol | P cho mỗi photon |
| ---: | ---: | ---: | ---: |
| 2 | 10,0 | 3,1 | 0,31 |
| 4 | 20,0 | 5,6 | 0,28 |
| 8 | 40,0 | 8,8 | 0,22 |

Table: Bản báo cáo 2, tự nghĩ ra.

*Trung bình của ba số là 0,27. Đó là hiệu suất của T.*

**Chưa có người nào làm thử bài này** khi có chương này trong tay. Một chương trình đã tính các con số của cả hai bản báo cáo.

::: lab lab:qyd-a-paper-report (Đọc hai bản báo cáo) {kind=data data=two-reports}

1. *Bốn từ.* Cầm bút chì và tìm sự kiện, bước sóng, chữ "bị hấp thụ" và chất chuẩn trong mỗi bản báo cáo. Ghi lại những gì bạn thấy và những gì còn thiếu.
2. *Bản báo cáo 1.* Mỗi cuvette đã nhận phần nào của ánh sáng? Hãy tính lại hiệu suất.
3. *Độ không đảm bảo của nó.* Chất chuẩn có 5 phần trăm. Mỗi số đếm sản phẩm có 2 phần trăm. Hãy gộp cả ba lại.
4. *Bản báo cáo 2.* Ba con số ở cột cuối thay đổi thế nào theo thời gian? Hãy vẽ chúng theo thời gian và kẻ một nét thẳng qua chúng.
5. *Sửa.* Hiệu suất của T nằm ở đâu trên nét ấy? Vì sao trung bình là con số sai?
6. *Viết đầy đủ.* Viết một câu cho mỗi bản báo cáo, có sự kiện, bước sóng, chất chuẩn và độ không đảm bảo.
7. *Một lá thư.* Viết ba câu cho các tác giả của một bản báo cáo. Hãy nói điều gì tốt, điều gì còn thiếu, và họ nên làm gì.

:::

## So sánh {#sec:qyd-reports-compare}

*Bản báo cáo 1.* Chất chuẩn đã nhận $1 - 10^{-2{,}00} = 0{,}990$ của ánh sáng, còn S chỉ nhận $1 - 10^{-0{,}25} = 0{,}438$. Vậy

$$ \Phi = \qty{0.60}{} \times \frac{\qty{0.55}{}/\qty{0.438}{}}{\qty{3.00}{}/\qty{0.990}{}} = \qty{0.25}{} . $$

Hơn một nửa ánh sáng đi xuyên qua S và ra ở phía sau, và bản báo cáo đã tính phần ấy vào hoá đơn của S. Độ không đảm bảo là $\sqrt{5^2 + 2^2 + 2^2} = 5{,}7$ phần trăm, tức 0,014.

*Viết đầy đủ:* "Với ánh sáng 365 nm, 0,25 ± 0,01 phân tử sản phẩm được tạo ra cho mỗi photon mà S hấp thụ, đo so với R có 0,60 ± 0,03."

*Bản báo cáo 2.* Hiệu suất giảm trong khi chất lỏng chuyển sang vàng. Vậy một thứ màu vàng nhận mất một phần ánh sáng, và đó chính là sản phẩm. Lúc đầu chưa có sản phẩm. Đường thẳng qua các điểm là $0{,}34 - 0{,}015\,t$ với $t$ tính bằng phút, và ở $t = 0$ nó có 0,34. Số trung bình 0,27 không thuộc về phân tử nào. Nó sẽ ra khác nếu người ta dừng ở những lúc khác.

*Viết đầy đủ:* "Với ánh sáng 365 nm, lúc đầu có 0,34 phân tử P được tạo ra cho mỗi photon mà T hấp thụ, đo so với R có 0,60 ± 0,03." Bản báo cáo không nói gì về độ không đảm bảo của các số đếm, nên bạn không thể viết nhiều hơn 5 phần trăm của chất chuẩn, khoảng 0,02. Đây là một câu cho lá thư của bạn.

Lá thư của bạn có bắt đầu bằng một điều tốt không? Bản báo cáo 2 có một điểm đáng khen thật sự. Các tác giả đã dừng ba lần và in cả ba con số. Nếu họ chỉ in số trung bình thì không ai sửa được nó.

## Thay đổi một điều {#sec:qyd-reports-change}

Năm năm sau, R được đo lại, và hiệu suất của nó là 0,66. Hãy sửa cả hai câu thêm một lần nữa. Bạn mất bao lâu? Và sẽ mất bao lâu nếu các bản báo cáo không nêu tên chất chuẩn của mình?
