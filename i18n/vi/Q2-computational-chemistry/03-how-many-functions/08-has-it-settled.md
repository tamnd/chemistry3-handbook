---
title: Nó đã đứng yên chưa?
source: content/Q2-computational-chemistry/03-how-many-functions/08-has-it-settled.md
source_hash: "9019434a"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thí nghiệm với dữ liệu có sẵn.** Bạn cần một chương trình bảng tính hoặc một máy tính bỏ túi, và giấy kẻ ô vuông. Nó mất khoảng một giờ.

## Câu hỏi

Bạn cần bộ hàm nhỏ nhất mà đủ tốt. Đủ tốt cho việc gì?

::: lab lab:bas-has-it-settled (Chín bộ hàm cho một phân tử) {kind=data data=set-trials}

Bảng này có năm kết quả cho một phân tử nước tính bằng HF trong chín bộ hàm. Năng lượng được tính ở hình dạng của @sec:bas-ladder-energy và cũng có mặt ở đó. Bốn con số kia thuộc về đáy thung lũng của từng bộ: độ dài liên kết, góc, moment lưỡng cực và số sóng của dao động uốn.

| Bộ hàm | Số hàm | Năng lượng, $E_\mathrm{h}$ | O-H, pm | Góc, độ | Moment lưỡng cực, D | Dao động uốn, cm⁻¹ |
| --- | --- | --- | --- | --- | --- | --- |
| STO-3G | 7 | −74,96303 | 98,94 | 100,03 | 1,709 | 2170 |
| 3-21G | 13 | −75,58541 | 96,67 | 107,68 | 2,387 | 1799 |
| 6-31G | 13 | −75,98397 | 94,96 | 111,55 | 2,501 | 1737 |
| 6-31G\* | 18 | −76,00911 | 94,76 | 105,58 | 2,191 | 1826 |
| cc-pVDZ | 24 | −76,02677 | 94,63 | 104,61 | 2,044 | 1776 |
| aug-cc-pVDZ | 41 | −76,04139 | 94,36 | 105,93 | 1,965 | 1744 |
| def2-TZVP | 43 | −76,05900 | 94,21 | 106,51 | 2,111 | 1735 |
| cc-pVTZ | 58 | −76,05713 | 94,06 | 106,00 | 1,988 | 1753 |
| aug-cc-pVTZ | 92 | −76,06057 | 94,10 | 106,31 | 1,939 | 1745 |

Table: Nước tính bằng HF trong chín bộ hàm. Chúng tôi tự tính.

**Việc của bạn.**

1. **Đoán.** Xếp thứ tự năm con số: con số nào đứng yên trước, con số nào sau cùng?
2. **Lấy hàng cuối làm điểm cuối.** Với mỗi con số và mỗi bộ hàm, tính khoảng cách đến hàng ấy. Với năng lượng, hãy dùng kJ/mol.
3. **Vẽ.** Đặt số hàm theo chiều ngang, trên một thang mà những bước bằng nhau ứng với những thừa số bằng nhau. Vẽ năm khoảng cách thành năm đồ thị nhỏ, cái này dưới cái kia.
4. **Chọn.** Tìm bộ nhỏ nhất cho từng việc trong ba việc: độ dài liên kết đúng đến 0,5 pm, moment lưỡng cực đúng đến 0,05 D, số sóng đúng đến 20 cm⁻¹.
5. **Tìm sự may mắn.** Có bộ nhỏ nào làm được một việc mà bộ lớn hơn kế tiếp lại không làm được không? Bạn có tin nó không?
6. Viết một câu cho báo cáo: nêu tên việc, tên bộ hàm, và bước kế tiếp đã dời con số đi bao xa.

:::

## So sánh

Hãy tự làm trước đã.

**Thứ tự.** Độ dài đứng yên trước tiên: từ 6-31G trở đi, nó cách hàng cuối không quá 1 pm. Góc đến sau. Nó lớn quá 5,2 độ trong 6-31G, và từ đó về sau cách không quá 2 độ. Dao động uốn đứng yên ở aug-cc-pVDZ, và moment lưỡng cực thì sau cùng. Năng lượng hoàn toàn chưa đứng yên: từ cc-pVTZ đến hàng cuối, nó vẫn còn hạ 9,0 kJ/mol.

**Ba việc.**

| Việc | Bộ nhỏ nhất | Khoảng cách đến hàng cuối |
| --- | --- | --- |
| độ dài liên kết đúng đến 0,5 pm | aug-cc-pVDZ | 0,26 pm |
| moment lưỡng cực đúng đến 0,05 D | aug-cc-pVDZ | 0,03 D |
| số sóng đúng đến 20 cm⁻¹ | 6-31G, nhờ may mắn | 8 cm⁻¹ |

cc-pVDZ trượt việc thứ nhất chỉ một sợi tóc, với 0,53 pm. Ở việc thứ hai, hãy nhìn def2-TZVP. Nó có nhiều hàm hơn aug-cc-pVDZ mà trượt rất xa, với 0,17 D.

**Sự may mắn.** Ở việc thứ ba, 6-31G chỉ lệch 8 cm⁻¹. Bộ kế tiếp, 6-31G\*, lớn hơn mà lệch đến 81 cm⁻¹. Một con số đã đứng yên thì không nhảy đi nữa. Vậy ở đây đừng tin 6-31G. Hãy lấy aug-cc-pVDZ, chỉ lệch 1 cm⁻¹, và xem ba bộ sau nó vẫn ở trong vòng 10 cm⁻¹.

**Câu viết.** Một câu dùng được: "Dao động uốn của nước tính bằng HF được tính trong aug-cc-pVDZ, và trong aug-cc-pVTZ nó dời đi 1 cm⁻¹."

**Điều bảng này không nói được.** Mọi con số đều là con số HF. Hàng cuối là điểm cuối của bảng này, không phải phân tử đo được. Và một phân tử khác có thể cần một bộ khác: một bảng cho nước nói rất ít về một ion.
