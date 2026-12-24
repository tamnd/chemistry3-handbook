---
title: Tệp từ thiết bị đo
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/index.md
source_hash: 0629265a
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:fil-opening {fig=f5-03-opening-two-points width=1}
Bảy dòng của một tệp có thật. Trước mỗi dấu chấm phẩy là thời gian tính bằng phút, sau dấu ấy là số đo của thiết bị. Dữ liệu: Frère, Verlaine và Matagne 2023 [@frere2023].
:::

Một phòng thí nghiệm ở Liège đo xem một enzyme làm việc nhanh đến đâu. Mỗi giây có hai số đo, kéo dài hơn một phút một chút. Các nhà khoa học đưa các tệp lên mạng để ai cũng có thể tính lại điều họ đã tính. Đó là khoa học tốt, và chúng ta biết ơn họ. Rồi bạn mở một tệp ra và gặp dòng này:

```text
1.091.667;0.1593
```

Đó là thời điểm nào? Một phút? Một nghìn phút? Và làm sao một con số lại có hai dấu thập phân?

Không ai gõ như vậy cả. Thiết bị cũng không đo ra như vậy. Ở đâu đó trên đường từ ngọn đèn đến mạng internet, một chương trình đã đổi thời gian mà không nói với ai. Trong tệp này, 13 trong 133 thời điểm trông như thế. Người cẩn thận thấy chúng thì dừng lại và hỏi. Chương trình cẩu thả cũng gặp chúng. Có thể nó bỏ chúng đi và vẽ một đường cong kết thúc quá sớm. Cũng có thể nó bỏ nhầm dấu chấm và đặt một số đo vào một giờ chưa từng có.

::: figure fig:fil-three-views {fig=f5-03-three-views-file width=1}
Cùng một phép đo dưới ba cách nhìn. Phẩm màu trong ống đo đổi màu khi một vòng trong phân tử của nó mở ra. Thiết bị đếm ánh sáng. Thứ đến tay bạn là một đoạn chữ có dấu chấm phẩy.
:::

Trong chương này bạn học đọc những tệp như vậy. Trước hết bạn nhìn bằng chính mắt mình, sau đó mới dùng chương trình. Bạn đọc các bảng, và đọc cả một phổ được nén chặt đến mức trông không còn giống những con số. Bạn hỏi xem tệp *không* nói điều gì. Và cuối chương, bạn sửa 13 thời điểm kia sao cho ai cũng thấy được bạn đã làm gì.

Như ở Chương 1, bạn không cần máy tính. Mọi kết quả in ra đều có trên trang.

## Mục tiêu

Sau chương này bạn có thể:

- nhìn một tệp mới trong năm phút và tìm ra phần lớn lỗi của nó trước khi chạy chương trình nào;
- nói xem chương trình đọc biến các dòng thành các cột ra sao, và vì sao nó nên dừng lại khi có điều không hiểu;
- mở một dòng phổ đã nén bằng tay, từng dấu một;
- kể ra những gì còn thiếu bên cạnh các con số, và viết tấm thẻ đi kèm chúng;
- sửa một tệp mà không chạm vào nó.

## Bạn đã sẵn sàng chưa?

1. Màn hình của cân hiện 48,2 g. Trong ba thứ sau, thứ nào thuộc về dữ liệu thô: 48,2 g, số hiệu của chiếc cân, khối lượng đã trừ cái đĩa?
2. Trong Go, `formula.Parse` trả về hai thứ gì, và bạn nhìn thứ nào trước?
3. `number, found := atoms["O"]` cho bạn biết điều gì mà `number := atoms["O"]` không cho biết?
4. 0,008333 phút dài bao nhiêu giây?

Đây là đáp án. Câu 1: hai thứ đầu thuộc về dữ liệu thô. Thứ ba đã qua tính toán (@def:nbk-raw-data). Câu 2: nó trả về một map chứa các nguyên tử và một lỗi, và bạn nhìn lỗi trước (@sec:hlo-error-value). Câu 3: `found` cho biết cái tên ấy có trong map hay không, vì một tên không có trong đó cũng cho 0. Câu 4: $0{,}008333 \times 60 = \qty{0.5}{s}$.

## Dự đoán

Một phổ được lưu theo hai cách. Tệp thứ nhất ghi các con số bình thường, giữa chúng có dấu cách. Tệp thứ hai được nén, chỉ còn chưa đến một nửa số kí tự. Bây giờ mỗi tệp bị mất một kí tự. Tệp nào dễ sửa hơn, và ở tệp nào bạn sẽ *nhận ra* chỗ mất? Hãy viết cả hai câu trả lời ra giấy. Rồi so với @sec:fil-one-lost.
