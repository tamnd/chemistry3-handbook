---
title: Ghi chú
source: content/Q2-computational-chemistry/10-spectra-from-a-file/notes.md
source_hash: "2bd90dde"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Người ta đã dùng các danh sách hệ số hiệu chỉnh ít nhất ba mươi năm nay. Một danh sách dài là của A. P. Scott và L. Radom, năm 1996 [@scottradom1996]. Chúng tôi chỉ mới thấy tên bài. Các hệ số trong chương này đến từ một cơ sở dữ liệu mà ai cũng đọc được [@cccbdbscale2022]. Nó cho một hệ số cho mỗi cặp trong rất nhiều cặp gồm phương pháp và bộ hàm.
:::

::: note {for=history}
Năm 2010, S. G. Smith và J. M. Goodman đưa ra một cách biến các độ lệch của độ chuyển dịch thành một xác suất, mang tên DP4 [@smithgoodman2010]. Chúng tôi chỉ biết bài này qua bản tóm tắt. Chúng tôi đã đọc bài về một chương trình mới hơn, tự nó đi từ tín hiệu thô của thiết bị đến xác suất [@howarth2020].
:::

## Các con số của chúng tôi

*Các con số tính được.* Các sóng và cường độ của formaldehyde với B3LYP/6-31G* là lần chạy của chính chúng tôi. Chúng ở trong `data/Q2/spectra-5`, cùng với chương trình đã làm ra chúng. Mọi sóng tính được khác đến từ cơ sở dữ liệu của NIST [@cccbdbwaves2022], và chúng tôi chép chúng vào `data/Q2/waves-6-31gs`. Với formaldehyde chúng tôi có cả hai, và chúng khác nhau nhiều nhất là 2,3 cm⁻¹. Còn ba lần chạy nữa cho các sóng và những lần chạy cho các độ chắn thì chưa đến. @rem:irn-pair-to-come và @rem:irn-shifts-to-come nói chúng sẽ mang lại điều gì.

*Bộ hàm.* 6-31G* là một bộ nhỏ. Với các cường độ và các độ chắn, nhiều người sẽ lấy một bộ lớn hơn. Chúng tôi giữ nguyên một bộ này, và phần lớn giữ một phương pháp, vì hệ số và đường thẳng sửa được một phần sai số của nó, và vì bạn lặp lại được các lần chạy trên một máy tính nhỏ.

*Các đường cong đo được.* Các màng ở khoảng 10 K, và vài màng trong số đó là thuỷ tinh. Đường cong của ethanol, methanol, propene và acetic acid có lẫn một chút ánh sáng bị hắt lại ở các bề mặt. Vì vậy đừng so các chiều cao chặt hơn mức mười hay hai mươi phần trăm.

*Hai loại con số cho một dải.* Với formaldehyde, các dải là những dải đã làm tròn trong một bảng năm 1972. Các cường độ là của một bài báo năm 1982, lấy từ cơ sở dữ liệu.

*Điều chưa ai làm.* Chưa có người nào làm hết hai bài thực hành. Ba đồ thị trong câu tự kiểm tra về việc phân xử là do chúng tôi nghĩ ra.

## Một câu hỏi còn bỏ ngỏ

Vì sao một hệ số lại làm tốt đến thế cho nhiều loại chuyển động đến vậy? Chúng tôi đã nêu hai sai số, và với hydrogen chloride chúng tôi cho được độ lớn của sai số thứ hai. Với một phân tử có nhiều nguyên tử, sai số thứ hai là một tổng trên mọi cặp chuyển động. Có những cặp làm một dải hạ xuống, có những cặp nâng nó lên. Không ai hứa rằng tổng ấy là cùng một phần của mỗi sóng. Một chương trình tính được các cặp này, với một cái giá. Phần còn lại sau đó gần với một hệ số chung hơn, hay xa hơn?

## Chương này dẫn đến đâu

Chương 11 rời trạng thái cơ bản của đám mây. Q8 có các màu sắc, ở đó một con số trong tệp lệch khỏi dải vì một lí do khác. A2 đi tiếp với việc đọc phổ, và Chương 13 của nó có tỉ lệ khả năng của một giả thuyết.

## Các sách khác

A2, các Chương 2, 6 và 7 là phía đo đạc của chương này. P5, các Chương 4, 6 và 10 có các lí do của những dải và của bề rộng của chúng.

## Hãy trò chuyện

1. Một tạp chí yêu cầu các tác giả đặt một phổ tính được cạnh phổ đo được. Một phép khớp tốt chứng tỏ điều gì, và không chứng tỏ điều gì?
2. Một công ty bán một chương trình nêu tên một chất từ phổ của nó và in ra "99 %". Bạn hỏi ba câu nào?
3. Bạn được tính mười ứng viên bằng một phương pháp rẻ, hoặc hai ứng viên bằng một phương pháp đắt. Khi nào bạn chọn cách nào?

Và một việc để làm. Hãy tìm một bài báo có một phổ hồng ngoại tính được. Tìm bốn thứ: phương pháp, bộ hàm, hệ số và bề rộng. Kể cho ai đó biết bạn đã không tìm thấy thứ nào.
