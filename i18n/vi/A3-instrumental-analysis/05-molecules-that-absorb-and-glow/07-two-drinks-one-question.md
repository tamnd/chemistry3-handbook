---
title: "title: Hai loại nước, một câu hỏi"
source: content/A3-instrumental-analysis/05-molecules-that-absorb-and-glow/07-two-drinks-one-question.md
source_hash: d557b18b
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong hai loại nước, loại nào có nhiều quinine hơn, A hay B? Năm nhóm đã đo cả hai. Mười kết quả của họ là số liệu thật, và ai cũng dùng được tự do [@harcher2025]. Giờ đến lượt bạn nói chúng có nghĩa gì.

**Hãy viết ra một dự đoán.** Nhìn bảng mười giây. A, B, hay không loại nào?

::: lab lab:glw-five-groups (Nước A có nhiều quinine hơn nước B không?) {kind=data data=A3/tonic-water-groups}
**Chưa có người nào làm thử.** Cả bài chỉ làm việc với các con số. Không ai cần đến hai loại nước ấy.

Bảng cho lượng quinine trong nước tonic, tính bằng mg/L, đúng như bài báo nêu.

| Nhóm | 1 | 2 | 3 | 4 | 5 |
| --- | --: | --: | --: | --: | --: |
| A | 61,76 | 60,23 | 64,67 | 68,78 | 67,57 |
| B | 60,48 | 65,52 | 63,19 | 66,09 | 67,21 |

Table: Mười kết quả.

1. **Hai trung bình.** Tính trung bình của A và trung bình của B. Cái nào lớn hơn, và lớn hơn bao nhiêu?
2. **Năm hiệu.** Với mỗi nhóm, tính A trừ B. Bao nhiêu nhóm tìm thấy nhiều hơn trong A?
3. **Trung bình và độ phân tán.** Tính trung bình và độ lệch chuẩn của năm hiệu (@def:sca-standard-deviation). Chia độ lệch chuẩn cho $\sqrt 5$ (@law:sca-mean-of-many).
4. **Phán xét.** Hiệu trung bình có lớn hơn hai lần con số của bước 3 không?
5. **Câu của bạn.** Viết một câu cho người phải chọn giữa A và B theo lượng quinine. Đừng nói nhiều hơn những gì các con số nói.
:::

## Cùng tính {#sec:glw-lab-groups}

Hãy làm xong phần của mình rồi mới đọc tiếp.

**Các trung bình** là 64,60 và 64,50. A nhiều hơn 0,10.

**Các hiệu** là +1,28; −5,29; +1,48; +2,69 và +0,36. Bốn trong năm nhóm tìm thấy nhiều hơn trong A! Nghe như một câu trả lời. Nhưng một đồng xu rơi năm lần thì trong 3 trên 8 trường hợp nó hiện cùng một mặt bốn hoặc năm lần.

**Trung bình và độ phân tán.** Trung bình là 0,10. Độ lệch chuẩn là 3,13, và chia cho $\sqrt 5$ thì được 1,40. Vậy hiệu là $0{,}10 \pm 1{,}40$ mg/L.

**Phán xét.** 0,10 nhỏ hơn 2,80 rất nhiều. *Ta không thể nói loại nào có nhiều hơn.*

Giờ hãy cẩn thận với câu viết. "Cả hai có cùng một lượng" **không** phải là điều các con số nói. A có thể nhiều hơn B 2 mg/L, hoặc B nhiều hơn A 2 mg/L, mà năm nhóm này vẫn không thấy được. Một câu tốt là: "Nếu hai loại khác nhau thì chúng khác nhau chưa đến chừng 4 mg/L, và năm nhóm là quá ít để thấy điều đó."

Vì sao là 4 mà không phải 2,8? Hệ số 2 của bước 4 là một quy tắc thô, dùng cho nhiều giá trị. Năm giá trị nói được rất ít về độ phân tán của chính chúng, nên người cẩn thận lấy 2,78, và với bốn giá trị thì lấy 3,18. Những hệ số như thế nằm trong các bảng thống kê, dưới chữ $t$.

Vì sao ta lấy các hiệu mà không lấy độ phân tán của A và của B? Vì mỗi nhóm có cái thước riêng (@sec:glw-groups). Một dung dịch chuẩn hơi đậm làm A và B sai cùng nhau. Phép trừ loại bỏ điều đó. Ở đây nó không giúp được nhiều, vì nhóm 2 khác hẳn mọi nhóm kia.

## Thay đổi một điều {#sec:glw-lab-groups-change}

Bỏ nhóm 2 ra, rồi tính lại các bước 2 đến 4. Giờ hiệu trung bình là 1,45, và độ không đảm bảo của nó là 0,48. Bỗng nhiên A có vẻ nhiều hơn, nhiều hơn những ba lần độ không đảm bảo! Nhưng giờ chỉ còn bốn giá trị, và chúng đòi hệ số 3,18. Vậy ngay cả điều này cũng không rõ.

Một nhóm quyết định tất cả. Thế ai được phép bỏ nhóm 2 ra? Không ai cả, trừ khi có một lí do tìm thấy trong sổ ghi chép chứ không phải trong kết quả. Chương 13 trở lại với mười con số này, với những công cụ tốt hơn.

Cần bao nhiêu nhóm để thấy một hiệu 1 mg/L? Hai lần độ không đảm bảo phải nhỏ hơn 1, vậy $2 \times 3{,}13/\sqrt n < 1$, và $n$ là 40.
