---
title: Chín kết quả và hai mẫu kiểm soát
source: content/A1-quantitative-analysis/14-quality/08-nine-results-and-two-controls.md
source_hash: 9e36f87e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một huyết thanh, chín con số {#sec:qua-nine-question}

Bạn có một cây bút chì, giấy kẻ ô vuông và báo cáo của NIST về một cuộc so sánh năm 2013. Bạn không chạm vào huyết thanh nào. Câu hỏi là: *ai đo dở, và ai chỉ có một phương pháp bị nghiêng?*

::: lab lab:qua-nine-laboratories (Chín phòng thí nghiệm) {kind=data data=rr38}

Bảng có vitamin C tính bằng µmol/L cho hai mẫu kiểm soát và cho mẫu S38:4 [@duewer2014]. Hai mẫu kiểm soát chứa 15,4 và 46,2.

| Phòng thí nghiệm | Mẫu kiểm soát thấp | Mẫu kiểm soát cao | S38:4 |
| --- | --- | --- | --- |
| MB | 13,9 | 45,4 | 57,0 |
| MC | 16,2 | 48,3 | 57,2 |
| MG | 15,1 | 46,6 | 57,8 |
| MH | 15,7 | 46,8 | 53,9 |
| MI | 14,6 | 58,8 | 73,3 |
| MJ | 23,8 | 53,4 | 62,2 |
| MN | 15,5 | 43,5 | 57,7 |
| NF | 15,3 | 43,7 | 53,6 |
| NM | 12,7 | 42,5 | 52,8 |

1. *Nhìn.* Vẽ chín kết quả của S38:4 thành các điểm trên một đường thẳng. Đánh dấu trung vị. Tính trung bình và độ lệch chuẩn, bằng µmol/L và bằng phần trăm.
2. *Đoán.* Hãy nhìn hai mẫu kiểm soát. Phòng nào bị dịch? Phòng nào bị nghiêng? Viết các tên ra trước khi bạn tính.
3. *Tính.* Tìm $a$ và $b$ của @eq:qua-shift-tilt cho mỗi phòng thí nghiệm.
4. *Chữa.* Hiệu chỉnh S38:4 cho cả chín phòng. Tính lại trung bình và độ lệch chuẩn.
5. *Phán xét.* Với bao nhiêu phòng thí nghiệm thì sự hiệu chỉnh đưa kết quả đến gần trung vị 57,2 hơn? Với bao nhiêu phòng thì không?
6. *Dừng.* Lá thư muốn các mẫu kiểm soát nằm giữa 13,9 và 17,1 và giữa 41,5 và 50,7. Lẽ ra ai phải dừng trước khi đo các mẫu? Các phòng còn lại phân tán bao nhiêu khi không hiệu chỉnh gì?

:::

## So sánh {#sec:qua-nine-compare}

**Nhìn.** Trung vị là 57,2, trung bình là 58,4 và độ lệch chuẩn là 6,3 µmol/L, hay 10,8 phần trăm.

**Đoán.** MJ bị dịch: cả hai mẫu kiểm soát đều quá cao, hơn 8,4 và hơn 7,2. MI bị nghiêng: mẫu kiểm soát thấp thì đúng còn mẫu cao thì quá cao, hơn 12,6.

**Tính và chữa.** Các con số này lấy từ bảng đã in. Báo cáo có nhiều chữ số hơn, nên các giá trị của nó hơi khác (@sec:qua-two-controls).

| Phòng thí nghiệm | $b$ | $a$ | Đã hiệu chỉnh |
| --- | --- | --- | --- |
| MB | 1,02 | −1,9 | 57,5 |
| MC | 1,04 | 0,2 | 54,7 |
| MG | 1,02 | −0,7 | 57,2 |
| MH | 1,01 | 0,2 | 53,2 |
| MI | 1,44 | −7,5 | 56,3 |
| MJ | 0,96 | 9,0 | 55,4 |
| MN | 0,91 | 1,5 | 61,8 |
| NF | 0,92 | 1,1 | 56,9 |
| NM | 0,97 | −2,2 | 56,8 |

Bây giờ trung bình là 56,7, và độ lệch chuẩn là 2,4 µmol/L, hay 4,2 phần trăm. (Báo cáo có 56,5, vì nó tính với nhiều chữ số hơn những gì nó in ra.)

**Phán xét.** Sự hiệu chỉnh giúp năm phòng thí nghiệm: MG, MI, MJ, NF và NM. Nó làm hại MC, MH, MB và MN. Với MB, thiệt hại là một phần mười đơn vị. MI được lợi nhiều nhất, hơn hẳn các phòng khác: phòng ấy vốn cách trung vị 16,1 đơn vị, và bây giờ là 0,9.

**Dừng.** MI, MJ và NM. Không có họ, sáu phòng còn lại có trung bình 56,2 với độ lệch chuẩn 1,9, hay 3,4 phần trăm. Vậy quy tắc trong lá thư làm tốt không kém sự hiệu chỉnh, mà nó không cần công thức nào.

Có một điều mà cả hai cách đều không cho bạn biết được: trong chai có gì. Cả chín phòng có thể cùng nghiêng về một phía, và khi ấy trung vị cũng nghiêng theo họ.

## Thay đổi một điều {#sec:qua-nine-change}

Hãy làm việc 4 và việc 5 cho một mẫu khác. S38:2 nằm giữa hai mẫu kiểm soát. Chín phòng tìm được 21,7; 24,0; 23,5; 22,4; 26,2; 29,7; 23,3; 24,0 và 21,2, theo cùng thứ tự. Bạn chờ đợi ở đây sự hiệu chỉnh làm tốt hơn hay kém hơn so với S38:4? Hãy đưa ra lí do của bạn trước.
