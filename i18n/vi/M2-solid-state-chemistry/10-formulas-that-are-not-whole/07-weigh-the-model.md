---
title: Cân thử mô hình
source: content/M2-solid-state-chemistry/10-formulas-that-are-not-whole/07-weigh-the-model.md
source_hash: 6a4c4d7d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã tính các con số trong phần "So sánh". Bài thực hành này cần một cây bút chì, giấy kẻ ô, một cây thước và một máy tính bỏ túi. Chúng tôi nghĩ nó mất 45 phút.

::: lab lab:fex-weigh-the-model (Cân thử mô hình) {kind=data data=M2/wustite-cells}

**Câu hỏi.** Sáu tinh thể wüstite đã được cân và đo vào năm 1933 [@jette1933]. Trong chúng, các chỗ của sắt trống, hay oxygen đã được thêm vào? Tôi nghĩ các khối lượng riêng đo được sẽ lệch trung bình ______ g/cm³ so với mô hình đúng.

Bạn cần @fig:fex-lab-weigh trên giấy. Khối lượng mol là 55,845 g/mol cho sắt và 15,999 g/mol cho oxygen.

1. Tính $x$ cho từng mẫu trong sáu mẫu, và điền cột thứ tư.
2. Tính thể tích của ô mạng theo cm³. Một cạnh 429,97 pm là $4{,}2997 \times 10^{-8}$ cm. Hãy giữ năm chữ số.
3. Tính khối lượng riêng khi có chỗ trống của sắt @eq:fex-empty. Làm bằng tay thì hai mẫu là đủ. Muốn làm cả sáu, một bảng tính trên máy sẽ nhanh hơn.
4. Chia cho $1 - x$, và bạn có khối lượng riêng khi oxygen được thêm vào @eq:fex-added.
5. Lấy "đo được trừ tính ra" cho cả hai mô hình, và viết giá trị trung bình vào dòng cuối. Mô hình nào ở lại?
6. Vẽ cạnh theo $x$ trên giấy kẻ ô. Đặt thước dọc theo các điểm. Khi $x$ tăng 0,01 thì cạnh ngắn đi bao nhiêu picômét?
7. Đi theo nét thẳng của bạn đến $x = 0$. Ở đó bạn đọc được cạnh nào? Mẫu gần nhất cách đó bao xa?
:::

::: figure fig:fex-lab-weigh {fig=m2-10-lab-weigh-the-model width=1}
Tờ giấy cho bài thực hành, với các con số của sáu tệp [@jette1933]. "KL riêng" là khối lượng riêng, tính bằng g/cm³.
:::

## So sánh {#sec:fex-weigh-compare}

Hãy làm xong bảng của bạn rồi hãy đọc tiếp.

| $x$ | Đo được | Chỗ của sắt trống | Oxygen thêm vào |
| ---: | ---: | ---: | ---: |
| 0,056 | 5,72 | 5,74 | 6,08 |
| 0,056 | 5,73 | 5,74 | 6,08 |
| 0,068 | 5,66 | 5,72 | 6,14 |
| 0,071 | 5,64 | 5,71 | 6,14 |
| 0,082 | 5,62 | 5,68 | 6,19 |
| 0,089 | 5,61 | 5,66 | 6,21 |

*Quyết định.* Với chỗ trống, chênh lệch trung bình là $-0{,}04$ g/cm³, còn với oxygen thêm vào là $-0{,}48$. Mô hình thứ nhất ở lại. Và hãy nhìn dọc xuống các cột: khối lượng riêng đo được *giảm* theo $x$, như trong mô hình thứ nhất, còn theo mô hình thứ hai thì nó phải tăng. Vậy riêng xu hướng cũng quyết định được, và nó không cần một thang đo chính xác.

*Phần còn lại.* Cả sáu giá trị đo được đều hơi thấp, thấp hơn từ 0,1 đến 1,2 phần trăm. Lỗ rỗng sẽ gây ra điều này. Chúng tôi không biết có phải do lỗ rỗng không.

*Cạnh.* Nó ngắn đi khoảng 0,57 pm cho mỗi 0,01 của $x$. Tại $x = 0$ nét thẳng cho 433 pm. Mẫu gần nhất ở 0,056, nên giá trị này là một phỏng đoán bằng thước.

## Bài thực hành này bỏ qua điều gì {#sec:fex-weigh-out}

*Một đơn vị cũ.* Năm 1933, các độ dài đo bằng tia X được ghi theo một đơn vị mà về sau người ta thấy lệch khoảng 0,2 phần trăm. Chúng tôi không biết cơ sở dữ liệu đã sửa điều này chưa. Nếu chưa, mọi khối lượng riêng của các mô hình đều cao hơn khoảng 0,6 phần trăm. Khi ấy mô hình thứ nhất còn hợp hơn nữa, và mô hình thứ hai vẫn hỏng.

*Các cụm.* Cả hai mô hình đều quá đơn giản. Trong wüstite thật, một số ion sắt nằm trong các hốc nhỏ (@sec:fex-clusters). Chúng vẫn được tính trong số sắt, nên khối lượng riêng không thấy chúng.
